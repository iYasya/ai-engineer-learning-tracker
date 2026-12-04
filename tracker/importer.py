"""Load the roadmap Markdown into the database.

The import is idempotent. Plan content is replaced on every run, progress is
kept: a task keeps its state when a task with the same text still exists in a
section with the same title of the same week, and week status, competency
scores and tracker values are only taken from the file when the database has
none yet. The import refuses to drop a week or a category that time entries
point to, and to silently lose plan content it does not know where to store.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from sqlalchemy import delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from tracker import markdown as md
from tracker import models as m
from tracker.roadmap import (
    COMPETENCY_HEADER,
    DOD_CHAPTER_PREFIX,
    PLAN_CHAPTER_PREFIX,
    TRACKER_PROJECTS,
    TRACKER_SECTION,
    TRACKER_STAGE,
    Roadmap,
    parse_roadmap,
)

TaskKey = tuple[int | None, str, str, int]  # week number, section title, text, occurrence


class ImportFailed(Exception):
    pass


@dataclass
class ImportSummary:
    stages: int
    weeks: int
    sections: int
    tasks: int
    tasks_kept: int
    warnings: list[str] = field(default_factory=list)


@dataclass
class _SectionPlan:
    week_number: int | None
    section: md.Section
    role: str | None


def _block_rows(
    block: md.Block, section_title: str
) -> tuple[str, dict[str, Any], list[tuple[str, bool]]] | None:
    if isinstance(block, md.ListBlock):
        tasks = [item for item in block.items if item.is_task]
        if tasks and len(tasks) != len(block.items):
            raise ImportFailed(f"section {section_title!r} mixes tasks and plain list items")
        if tasks:
            return "tasks", {}, [(item.text, bool(item.checked)) for item in tasks]
        return "list", {"ordered": block.ordered, "items": [i.text for i in block.items]}, []
    if isinstance(block, md.Paragraph):
        return "paragraph", {"parts": block.parts}, []
    if isinstance(block, md.Table):
        if section_title == TRACKER_SECTION:
            return "tracker", {}, []
        if block.header and block.header[0] == COMPETENCY_HEADER:
            return "competencies", {}, []
        return "table", {"header": block.header, "rows": [r.cells for r in block.rows]}, []
    if isinstance(block, md.CodeBlock):
        return "code", {"lang": block.lang, "text": block.text}, []
    if isinstance(block, md.Quote):
        return "quote", {"text": block.text}, []
    return None  # horizontal rules carry no content


def _check_nothing_dropped(roadmap: Roadmap, plan_lines: set[int]) -> None:
    """Plan chapter content is stored only as week sections; anything else would vanish."""
    week_lines = {week.line for week in roadmap.weeks}
    stored = {id(section) for week in roadmap.weeks for section in week.sections}
    for section in roadmap.sections:
        if section.line not in plan_lines or section.line in week_lines or id(section) in stored:
            continue
        if any(_block_rows(block, section.title) for block in section.blocks):
            raise ImportFailed(
                f"section {section.title!r} (line {section.line + 1}) has content that is not "
                "part of a week's level-3 subsection and would be lost"
            )


def _sections_to_store(roadmap: Roadmap) -> list[_SectionPlan]:
    plan_lines = {s.line for s in roadmap.chapter(PLAN_CHAPTER_PREFIX)}
    _check_nothing_dropped(roadmap, plan_lines)
    dod_line = next((s.line for s in roadmap.chapter(DOD_CHAPTER_PREFIX)[:1]), None)
    week_sections = {
        id(section): week.number for week in roadmap.weeks for section in week.sections
    }
    result: list[_SectionPlan] = []
    for section in roadmap.sections:
        if section.line in plan_lines:
            continue
        result.append(_SectionPlan(None, section, m.ROLE_DOD if section.line == dod_line else None))
    for week in roadmap.weeks:
        for section in week.sections:
            result.append(_SectionPlan(week_sections[id(section)], section, None))
    return result


async def _existing_task_states(session: AsyncSession) -> dict[TaskKey, tuple[bool, Any]]:
    rows = await session.execute(
        select(m.Week.number, m.Section.title, m.Task.text, m.Task.done, m.Task.done_at)
        .join(m.Block, m.Block.id == m.Task.block_id)
        .join(m.Section, m.Section.id == m.Block.section_id)
        .outerjoin(m.Week, m.Week.id == m.Section.week_id)
        .order_by(m.Section.position, m.Block.position, m.Task.position)
    )
    seen: Counter[tuple[int | None, str, str]] = Counter()
    states: dict[TaskKey, tuple[bool, Any]] = {}
    for week, title, text, done, done_at in rows:
        base = (week, title, text)
        states[(*base, seen[base])] = (done, done_at)
        seen[base] += 1
    return states


async def _upsert_setting(session: AsyncSession, key: str, value: str, overwrite: bool) -> None:
    setting = await session.get(m.Setting, key)
    if setting is None:
        session.add(m.Setting(key=key, value=value))
    elif overwrite:
        setting.value = value


async def import_roadmap(session: AsyncSession, path: Path) -> ImportSummary:
    roadmap = parse_roadmap(path.read_text(encoding="utf-8").split("\n"))
    if not roadmap.weeks:
        raise ImportFailed(f"{path} contains no weeks")
    now = datetime.now(UTC)
    warnings: list[str] = []

    # Settings: content is overwritten, tracker values only seeded.
    await _upsert_setting(session, m.SETTING_TITLE, roadmap.title, overwrite=True)
    await _upsert_setting(session, m.SETTING_SUBTITLE, roadmap.subtitle, overwrite=True)
    await _upsert_setting(
        session, m.SETTING_REVIEW_TEMPLATE, roadmap.review_template, overwrite=True
    )
    tracker = roadmap.tracker
    for key, name in ((m.SETTING_PROJECTS, TRACKER_PROJECTS), (m.SETTING_STAGE, TRACKER_STAGE)):
        if name in tracker:
            await _upsert_setting(session, key, tracker[name].value, overwrite=False)

    # Stages.
    stages = {s.number: s for s in (await session.scalars(select(m.Stage))).all()}
    for parsed in roadmap.stages:
        stage = stages.get(parsed.number)
        if stage is None:
            stage = stages[parsed.number] = m.Stage(number=parsed.number, title=parsed.title)
            session.add(stage)
        stage.title = parsed.title
    for number in set(stages) - {s.number for s in roadmap.stages}:
        await session.delete(stages.pop(number))
    await session.flush()

    # Weeks.
    checkpoints = roadmap.checkpoints
    weeks = {w.number: w for w in (await session.scalars(select(m.Week))).all()}
    for parsed in roadmap.weeks:
        week = weeks.get(parsed.number)
        if week is None:
            status = parsed.status if parsed.status in m.STATUSES else m.STATUSES[0]
            week = weeks[parsed.number] = m.Week(number=parsed.number, status=status)
            session.add(week)
        stage = stages.get(parsed.stage)
        week.stage_id = stage.id if stage else None
        week.title = parsed.title
        week.plan_hours = parsed.plan_hours
        week.checkpoint = checkpoints.get(parsed.number)
    for number in set(weeks) - {w.number for w in roadmap.weeks}:
        week = weeks.pop(number)
        used = await session.scalar(
            select(func.count()).select_from(m.TimeEntry).where(m.TimeEntry.week_id == week.id)
        )
        reviewed = await session.get(m.Review, week.id)
        if used or reviewed:
            raise ImportFailed(f"week {number} was removed but has time entries or a review")
        await session.delete(week)
    await session.flush()

    # Competencies: the score is progress, the target is plan content.
    competencies = {c.name: c for c in (await session.scalars(select(m.Competency))).all()}
    for position, parsed in enumerate(roadmap.competencies):
        competency = competencies.get(parsed.name)
        if competency is None:
            competency = competencies[parsed.name] = m.Competency(
                name=parsed.name, current=parsed.current
            )
            session.add(competency)
        competency.target = parsed.target
        competency.position = position
    for name in sorted(set(competencies) - {c.name for c in roadmap.competencies}):
        removed = competencies.pop(name)
        warnings.append(f"competency {name!r} was removed; its score was {removed.current}")
        await session.delete(removed)

    await session.execute(delete(m.ScoreLevel))
    session.add_all(m.ScoreLevel(level=k, meaning=v) for k, v in roadmap.score_scale.items())

    categories = {c.name: c for c in (await session.scalars(select(m.Category))).all()}
    for position, (name, hours) in enumerate(roadmap.categories.items()):
        category = categories.get(name)
        if category is None:
            category = categories[name] = m.Category(name=name)
            session.add(category)
        category.recommended_hours = hours
        category.position = position
    for name in set(categories) - set(roadmap.categories):
        category = categories.pop(name)
        used = await session.scalar(
            select(func.count())
            .select_from(m.TimeEntry)
            .where(m.TimeEntry.category_id == category.id)
        )
        if used:
            raise ImportFailed(f"category {name!r} was removed or renamed but has time entries")
        await session.delete(category)

    # Content: rebuilt from scratch, task state carried over by key.
    states = await _existing_task_states(session)
    await session.execute(delete(m.Section))
    seen: Counter[tuple[int | None, str, str]] = Counter()
    sections = task_count = kept = 0
    for position, plan in enumerate(_sections_to_store(roadmap)):
        section = m.Section(
            week_id=weeks[plan.week_number].id if plan.week_number else None,
            level=plan.section.level,
            title=plan.section.title,
            role=plan.role,
            position=position,
        )
        session.add(section)
        sections += 1
        block_position = 0
        for block in plan.section.blocks:
            rows = _block_rows(block, plan.section.title)
            if rows is None:
                continue
            kind, data, tasks = rows
            db_block = m.Block(section=section, position=block_position, kind=kind, data=data)
            block_position += 1
            session.add(db_block)
            for task_position, (text, checked) in enumerate(tasks):
                base = (plan.week_number, plan.section.title, text)
                key = (*base, seen[base])
                seen[base] += 1
                if key in states:
                    done, done_at = states[key]
                    kept += 1
                else:
                    done, done_at = checked, (now if checked else None)
                session.add(
                    m.Task(
                        block=db_block,
                        position=task_position,
                        text=text,
                        done=done,
                        done_at=done_at,
                    )
                )
                task_count += 1
    await session.flush()
    return ImportSummary(
        stages=len(stages),
        weeks=len(weeks),
        sections=sections,
        tasks=task_count,
        tasks_kept=kept,
        warnings=warnings,
    )
