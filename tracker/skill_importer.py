"""Load the skill tree (skills/*.md) into the database.

Idempotent: content (directions, targets, prerequisites,
tasks, quiz questions) is replaced on every run, progress is kept. A skill keeps
its quiz attempts, project and explanation while its slug stays; a skill task
keeps its state while a task with the same Ukrainian text stays in the same
skill. Removing a skill that has progress is reported as a warning, and a level
the import moves (added or removed tasks) is written to the journal.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from sqlalchemy import delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from tracker import journal
from tracker import models as m
from tracker.skill_repository import levels
from tracker.skills import SkillTree, load_tree

TaskKey = tuple[str, str, int]  # skill slug, Ukrainian text, occurrence


@dataclass
class SkillImportSummary:
    directions: int
    skills: int
    tasks: int
    tasks_kept: int
    questions: int
    warnings: list[str] = field(default_factory=list)


async def _task_states(session: AsyncSession) -> dict[TaskKey, tuple[bool, Any]]:
    rows = await session.execute(
        select(m.Skill.slug, m.SkillTask.text, m.SkillTask.done, m.SkillTask.done_at)
        .join(m.Skill, m.Skill.id == m.SkillTask.skill_id)
        .order_by(m.SkillTask.skill_id, m.SkillTask.position)
    )
    seen: Counter[tuple[str, str]] = Counter()
    states: dict[TaskKey, tuple[bool, Any]] = {}
    for slug, text, done, done_at in rows:
        base = (slug, text["uk"])
        states[(*base, seen[base])] = (done, done_at)
        seen[base] += 1
    return states


async def _progress_note(session: AsyncSession, skill: m.Skill) -> str | None:
    attempts = await session.scalar(
        select(func.count()).select_from(m.QuizAttempt).where(m.QuizAttempt.skill_id == skill.id)
    )
    done = await session.scalar(
        select(func.count())
        .select_from(m.SkillTask)
        .where(m.SkillTask.skill_id == skill.id, m.SkillTask.done)
    )
    parts = []
    if attempts:
        parts.append(f"{attempts} quiz attempts")
    if done:
        parts.append(f"{done} done tasks")
    if skill.project_url:
        parts.append("a project link")
    if skill.explanation:
        parts.append("an explanation")
    return ", ".join(parts) or None


async def import_tree(session: AsyncSession, tree: SkillTree) -> SkillImportSummary:
    warnings: list[str] = []

    directions = {d.slug: d for d in (await session.scalars(select(m.Direction))).all()}
    for position, group in enumerate(tree.groups):
        direction = directions.get(group.slug)
        if direction is None:
            direction = directions[group.slug] = m.Direction(slug=group.slug)
            session.add(direction)
        direction.title = group.title.as_dict()
        direction.summary = group.summary.as_dict() if group.summary else None
        direction.is_core = group.is_core
        direction.position = position
    await session.flush()

    states = await _task_states(session)
    skills = {s.slug: s for s in (await session.scalars(select(m.Skill))).all()}
    # Added or removed tasks can move a level; the journal records it like any other change.
    before = await levels(session, list(skills.values()))
    position = 0
    for group in tree.groups:
        for parsed in group.skills:
            skill = skills.get(parsed.slug)
            if skill is None:
                skill = skills[parsed.slug] = m.Skill(slug=parsed.slug)
                session.add(skill)
            skill.direction_id = directions[group.slug].id
            skill.title = parsed.title.as_dict()
            skill.description = parsed.description.as_dict()
            skill.project = parsed.project.as_dict()
            skill.sources = [{"title": s.title, "url": s.url} for s in parsed.sources]
            skill.position = position
            position += 1
    for slug in sorted(set(skills) - set(tree.skills)):
        removed = skills.pop(slug)
        if note := await _progress_note(session, removed):
            warnings.append(f"skill {slug!r} was removed together with {note}")
        await session.delete(removed)
    await session.flush()
    for slug in set(directions) - {g.slug for g in tree.groups}:
        await session.delete(directions.pop(slug))

    await session.execute(delete(m.SkillPrerequisite))
    await session.execute(delete(m.DirectionTarget))
    await session.execute(delete(m.SkillTask))
    await session.execute(delete(m.QuizQuestion))
    task_count = kept = questions = 0
    for slug, parsed in tree.skills.items():
        skill_id = skills[slug].id
        for index, required in enumerate(parsed.requires):
            session.add(
                m.SkillPrerequisite(
                    skill_id=skill_id, requires_id=skills[required].id, position=index
                )
            )
        seen: Counter[str] = Counter()
        for index, text in enumerate(parsed.tasks):
            key = (slug, text.uk, seen[text.uk])
            seen[text.uk] += 1
            done, done_at = states.get(key, (False, None))
            kept += key in states
            session.add(
                m.SkillTask(
                    skill_id=skill_id,
                    position=index,
                    text=text.as_dict(),
                    done=done,
                    done_at=done_at,
                )
            )
            task_count += 1
        for kind, items in parsed.quizzes.items():
            for index, question in enumerate(items):
                session.add(
                    m.QuizQuestion(
                        skill_id=skill_id,
                        kind=kind,
                        position=index,
                        text=question.text.as_dict(),
                        options=[
                            {"text": o.text.as_dict(), "correct": o.correct}
                            for o in question.options
                        ],
                        why=question.why.as_dict() if question.why else None,
                    )
                )
                questions += 1
    for group in tree.groups:
        for index, target in enumerate(group.targets):
            session.add(
                m.DirectionTarget(
                    direction_id=directions[group.slug].id,
                    skill_id=skills[target.skill].id,
                    middle=target.middle,
                    senior=target.senior,
                    position=index,
                )
            )
    await session.flush()
    existing = {s.id: s for s in skills.values() if s.id in before}
    for skill_id, after in (await levels(session, list(existing.values()))).items():
        if after != before[skill_id]:
            skill = existing[skill_id]
            levels_moved = {"from": before[skill_id], "to": after}
            journal.log(session, m.ACT_LEVEL, skill.title, skill_id=skill_id, **levels_moved)
    await session.flush()
    return SkillImportSummary(
        directions=len(tree.directions),
        skills=len(tree.skills),
        tasks=task_count,
        tasks_kept=kept,
        questions=questions,
        warnings=warnings,
    )


async def import_skills(session: AsyncSession, directory: Path) -> SkillImportSummary:
    return await import_tree(session, load_tree(directory))
