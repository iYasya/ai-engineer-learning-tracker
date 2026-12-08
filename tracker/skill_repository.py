"""Skill tree queries and progress updates used by the web app."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from datetime import UTC, datetime
from urllib.parse import urlparse

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from tracker import models as m
from tracker import tree as t
from tracker.repository import InvalidInput, NotFound

DIRECTION_KEY = "dir:"
MAX_URL = 500
MAX_EXPLANATION = 20_000


@dataclass
class TreeView:
    """The whole skill tree with the evidence and levels computed from progress."""

    directions: list[m.Direction]
    skills: list[m.Skill]
    evidence: dict[int, t.Evidence]
    requires: dict[str, list[str]]  # skill slug -> prerequisite slugs
    by_slug: dict[str, m.Skill] = field(init=False)

    def __post_init__(self) -> None:
        self.by_slug = {s.slug: s for s in self.skills}

    @property
    def core(self) -> m.Direction | None:
        return next((d for d in self.directions if d.is_core), None)

    def direction(self, slug: str) -> m.Direction | None:
        return next((d for d in self.directions if d.slug == slug and not d.is_core), None)

    def skills_of(self, direction: m.Direction) -> list[m.Skill]:
        return [s for s in self.skills if s.direction_id == direction.id]

    def level(self, skill: m.Skill) -> int:
        return self.evidence[skill.id].level

    def readiness(self, direction: m.Direction) -> t.Readiness:
        levels = {s.id: self.level(s) for s in self.skills}
        return t.readiness((levels[x.skill_id], x.middle, x.senior) for x in direction.targets)

    def ranked(self) -> list[tuple[m.Direction, t.Readiness]]:
        result = [(d, self.readiness(d)) for d in self.directions if not d.is_core]
        result.sort(key=lambda pair: (-pair[1].middle, -pair[1].senior, pair[0].position))
        return result

    def targets_by_slug(self, direction: m.Direction) -> dict[str, m.DirectionTarget]:
        slug_of = {s.id: s.slug for s in self.skills}
        return {slug_of[x.skill_id]: x for x in direction.targets}

    def used_in(self, skill: m.Skill) -> list[tuple[m.Direction, m.DirectionTarget]]:
        return [
            (d, x)
            for d in self.directions
            for x in d.targets
            if x.skill_id == skill.id and not d.is_core
        ]

    def direction_graph(self, direction: m.Direction) -> t.Layout:
        """The direction's target skills plus everything they require."""
        slug_of = {s.id: s.slug for s in self.skills}
        position = {s.slug: s.position for s in self.skills}
        keys = t.closure([slug_of[x.skill_id] for x in direction.targets], self.requires)
        return t.layout(sorted(keys, key=position.__getitem__), self.requires)

    def overview_graph(self) -> t.Layout:
        """The core trunk with every direction hanging off the core skills it builds on.

        A direction is linked only to the deepest core skills among its targets,
        so the picture stays readable while every core prerequisite stays implied.
        """
        core = self.core
        core_slugs = [s.slug for s in self.skills if core and s.direction_id == core.id]
        requires = {slug: self.requires.get(slug, []) for slug in core_slugs}
        keys = list(core_slugs)
        for direction in self.directions:
            if direction.is_core:
                continue
            targets = set(self.targets_by_slug(direction)) & set(core_slugs)
            implied = {r for slug in targets for r in t.closure([slug], requires)[1:]}
            key = DIRECTION_KEY + direction.slug
            requires[key] = [s for s in core_slugs if s in targets and s not in implied]
            keys.append(key)
        return t.layout(keys, requires)


async def load_tree(session: AsyncSession) -> TreeView:
    directions = list(
        (
            await session.scalars(
                select(m.Direction)
                .options(selectinload(m.Direction.targets))
                .order_by(m.Direction.position)
            )
        ).all()
    )
    skills = list((await session.scalars(select(m.Skill).order_by(m.Skill.position))).all())
    slug_of = {s.id: s.slug for s in skills}

    requires: dict[str, list[str]] = defaultdict(list)
    rows = await session.execute(
        select(m.SkillPrerequisite.skill_id, m.SkillPrerequisite.requires_id).order_by(
            m.SkillPrerequisite.skill_id, m.SkillPrerequisite.position
        )
    )
    for skill_id, requires_id in rows:
        requires[slug_of[skill_id]].append(slug_of[requires_id])

    evidence = {
        s.id: t.Evidence(
            project_done=s.project_done_at is not None,
            explanation_length=len((s.explanation or "").strip()),
        )
        for s in skills
    }
    tasks = await session.execute(
        select(m.SkillTask.skill_id, func.count(), func.count().filter(m.SkillTask.done)).group_by(
            m.SkillTask.skill_id
        )
    )
    for skill_id, total, done in tasks:
        evidence[skill_id].tasks_total = total
        evidence[skill_id].tasks_done = done
    attempts: dict[tuple[int, str], list[tuple[int, int]]] = defaultdict(list)
    for skill_id, kind, correct, total in await session.execute(
        select(
            m.QuizAttempt.skill_id, m.QuizAttempt.kind, m.QuizAttempt.correct, m.QuizAttempt.total
        )
    ):
        attempts[(skill_id, kind)].append((correct, total))
    for (skill_id, kind), scores in attempts.items():
        setattr(evidence[skill_id], kind, t.best_score(scores))
    return TreeView(directions, skills, evidence, dict(requires))


async def load_skill_tasks(session: AsyncSession, skill: m.Skill) -> list[m.SkillTask]:
    return list(
        (
            await session.scalars(
                select(m.SkillTask)
                .where(m.SkillTask.skill_id == skill.id)
                .order_by(m.SkillTask.position)
            )
        ).all()
    )


async def load_questions(session: AsyncSession, skill: m.Skill, kind: str) -> list[m.QuizQuestion]:
    if kind not in m.QUIZ_KINDS:
        raise NotFound(f"unknown quiz {kind!r}")
    return list(
        (
            await session.scalars(
                select(m.QuizQuestion)
                .where(m.QuizQuestion.skill_id == skill.id, m.QuizQuestion.kind == kind)
                .order_by(m.QuizQuestion.position)
            )
        ).all()
    )


async def load_attempts(session: AsyncSession, skill: m.Skill) -> list[m.QuizAttempt]:
    return list(
        (
            await session.scalars(
                select(m.QuizAttempt)
                .where(m.QuizAttempt.skill_id == skill.id)
                .order_by(m.QuizAttempt.created_at.desc(), m.QuizAttempt.id.desc())
            )
        ).all()
    )


# --- updates -----------------------------------------------------------------


async def skill_by_slug(session: AsyncSession, slug: str) -> m.Skill:
    skill = await session.scalar(select(m.Skill).where(m.Skill.slug == slug))
    if skill is None:
        raise NotFound(f"skill {slug!r} does not exist")
    return skill


async def set_skill_task(session: AsyncSession, task_id: int, done: bool) -> m.Skill:
    task = await session.get(m.SkillTask, task_id)
    if task is None:
        raise NotFound(f"skill task {task_id} does not exist: reload the page")
    if task.done != done:
        task.done = done
        task.done_at = datetime.now(UTC) if done else None
    skill = await session.get(m.Skill, task.skill_id)
    assert skill is not None
    return skill


@dataclass
class QuizResult:
    correct: int
    total: int
    passed: bool
    answers: list[dict]  # per question: id, chosen, right, ok, why


async def grade_quiz(
    session: AsyncSession, slug: str, kind: str, answers: dict[int, int]
) -> QuizResult:
    skill = await skill_by_slug(session, slug)
    questions = await load_questions(session, skill, kind)
    if not questions:
        raise NotFound(f"skill {slug!r} has no {kind} quiz")
    ids = {q.id for q in questions}
    if set(answers) - ids:
        # Ids change on every `tracker import`, so a page opened before it is stale.
        raise InvalidInput("this quiz has changed since the page was opened: reload the page")
    if missing := ids - set(answers):
        raise InvalidInput(f"answer every question: {len(missing)} left")
    results = []
    for question in questions:
        right = next(i for i, o in enumerate(question.options) if o["correct"])
        chosen = answers.get(question.id)
        results.append(
            {
                "id": question.id,
                "chosen": chosen,
                "right": right,
                "ok": chosen == right,
                "why": question.why,
            }
        )
    correct = sum(r["ok"] for r in results)
    session.add(m.QuizAttempt(skill_id=skill.id, kind=kind, correct=correct, total=len(questions)))
    return QuizResult(correct, len(questions), t.passed((correct, len(questions))), results)


def _valid_url(url: str) -> bool:
    parsed = urlparse(url)
    return parsed.scheme in ("http", "https") and bool(parsed.netloc) and " " not in url


async def set_project(session: AsyncSession, slug: str, url: str, done: bool) -> m.Skill:
    skill = await skill_by_slug(session, slug)
    url = url.strip()
    if url and (len(url) > MAX_URL or not _valid_url(url)):
        raise InvalidInput("the project link must be an http(s) URL")
    if done and not url:
        raise InvalidInput("a done project needs a link to the code")
    skill.project_url = url or None
    if done and skill.project_done_at is None:
        skill.project_done_at = datetime.now(UTC)
    elif not done:
        skill.project_done_at = None
    return skill


async def save_explanation(session: AsyncSession, slug: str, text: str) -> m.Skill:
    skill = await skill_by_slug(session, slug)
    if len(text) > MAX_EXPLANATION:
        raise InvalidInput(f"the explanation is longer than {MAX_EXPLANATION} characters")
    text = text.strip()
    skill.explanation = text or None
    skill.explanation_at = datetime.now(UTC) if text else None
    return skill
