"""Skill tree queries and progress updates used by the web app."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from datetime import UTC, datetime
from urllib.parse import urlparse

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from tracker import journal
from tracker import models as m
from tracker import skills as sk
from tracker import tree as t
from tracker.errors import InvalidInput, NotFound

GRAPH_ROW = 5  # nodes per graph row: fits the page width without scrolling
NEXT_SKILLS = 5  # how many skills outside the main direction the dashboard suggests
MAX_URL = 500
MAX_EXPLANATION = 20_000


@dataclass
class TreeView:
    """The whole skill tree with the evidence and levels computed from progress."""

    directions: list[m.Direction]
    skills: list[m.Skill]
    evidence: dict[int, t.Evidence]
    requires: dict[str, list[str]]  # skill slug -> prerequisite slugs
    main_direction_id: int | None = None  # the chosen main direction, None until picked
    by_slug: dict[str, m.Skill] = field(init=False)
    by_id: dict[int, m.Skill] = field(init=False)

    def __post_init__(self) -> None:
        self.by_slug = {s.slug: s for s in self.skills}
        self.by_id = {s.id: s for s in self.skills}

    @property
    def levels_total(self) -> int:
        return sum(self.level(s) for s in self.skills)

    @property
    def skills_with_level(self) -> int:
        return sum(1 for s in self.skills if self.level(s) > 0)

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

    @property
    def main(self) -> m.Direction | None:
        """The chosen main direction, or the best-ranked one until a choice is made."""
        chosen = next(
            (d for d in self.directions if d.id == self.main_direction_id and not d.is_core),
            None,
        )
        if chosen is not None:
            return chosen
        ranked = self.ranked()
        return ranked[0][0] if ranked else None

    def main_skill_ids(self) -> set[int]:
        """The target skills of the main direction."""
        main = self.main
        return {x.skill_id for x in main.targets} if main else set()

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

    def owner(self, skill: m.Skill) -> m.Direction:
        return next(d for d in self.directions if d.id == skill.direction_id)

    def _priority(self) -> dict[int, tuple[int, int, int]]:
        """Sort key per skill id: the best-ranked direction that targets it, core first
        on a tie, then the tree position."""
        rank = {d.id: index for index, (d, _) in enumerate(self.ranked())}
        best: dict[int, int] = {}
        for direction in self.directions:
            for x in direction.targets:
                if direction.id in rank:
                    best[x.skill_id] = min(best.get(x.skill_id, len(rank)), rank[direction.id])
        core = self.core
        return {
            s.id: (
                best.get(s.id, len(rank)),
                0 if core and s.direction_id == core.id else 1,
                s.position,
            )
            for s in self.skills
        }

    def available(self, skill: m.Skill) -> bool:
        """Every prerequisite is at least at AVAILABLE_FROM."""
        return all(
            self.level(self.by_slug[r]) >= t.AVAILABLE_FROM
            for r in self.requires.get(skill.slug, [])
        )

    def state(self, skill: m.Skill) -> str:
        """`locked`: untouched and a prerequisite is below AVAILABLE_FROM; `available`:
        can be learned now; `started`: has evidence but is not at the top; `done`: L4."""
        evidence = self.evidence[skill.id]
        if evidence.level >= t.MAX_LEVEL:
            return "done"
        if evidence.started:
            return "started"
        return "available" if self.available(skill) else "locked"

    def missing(self, skill: m.Skill) -> list[m.Skill]:
        """Prerequisites still below AVAILABLE_FROM."""
        return [
            self.by_slug[r]
            for r in self.requires.get(skill.slug, [])
            if self.level(self.by_slug[r]) < t.AVAILABLE_FROM
        ]

    def next_skills(self, count: int = NEXT_SKILLS) -> list[tuple[m.Skill, str]]:
        """Skills outside the main direction that can be moved up right now, whatever
        their level, with the step to take: started ones first (so finishing beats
        starting), then the available untouched ones, most useful first. Locked and
        finished skills are left out."""
        priority = self._priority()
        main = self.main_skill_ids()
        result = []
        for s in self.skills:
            evidence = self.evidence[s.id]
            if s.id in main or not evidence.next_step:
                continue
            if evidence.started:
                result.append((s, evidence.next_step))
            elif self.available(s):
                result.append((s, t.STEP_BASIC_QUIZ))
        result.sort(key=lambda pair: (not self.evidence[pair[0].id].started, priority[pair[0].id]))
        return result[:count]

    def next_steps(self) -> list[tuple[m.Skill, str]]:
        """The evidence that can be added right now to each target skill of the main
        direction, in tree order: the next step of a started skill, the basic quiz of an
        untouched one whose prerequisites are covered. Locked and finished skills are left
        out."""
        main = self.main_skill_ids()
        steps = []
        for s in self.skills:
            evidence = self.evidence[s.id]
            if s.id not in main or not evidence.next_step:
                continue
            if evidence.started:
                steps.append((s, evidence.next_step))
            elif self.available(s):
                steps.append((s, t.STEP_BASIC_QUIZ))
        return steps

    def direction_graph(self, direction: m.Direction) -> t.Layout:
        """The direction's target skills plus everything they require."""
        slug_of = {s.id: s.slug for s in self.skills}
        position = {s.slug: s.position for s in self.skills}
        keys = t.closure([slug_of[x.skill_id] for x in direction.targets], self.requires)
        return t.layout(sorted(keys, key=position.__getitem__), self.requires, max_row=GRAPH_ROW)

    def overview_graph(self) -> t.Layout:
        """Every skill of every direction, laid out by its prerequisites."""
        keys = [s.slug for s in self.skills]
        return t.layout(keys, self.requires, max_row=GRAPH_ROW)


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

    evidence = await _evidence(session, skills)
    main = await session.scalar(select(m.Preferences.main_direction_id))
    return TreeView(directions, skills, evidence, dict(requires), main)


async def _evidence(session: AsyncSession, skills: list[m.Skill]) -> dict[int, t.Evidence]:
    """The evidence of the given skills (all of them, or just one)."""
    evidence = {
        s.id: t.Evidence(
            project_done=s.project_done_at is not None,
            explanation_length=len((s.explanation or "").strip()),
        )
        for s in skills
    }
    ids = list(evidence)
    # Optional tasks do not count toward the tasks step.
    required = ~m.SkillTask.text["en"].astext.startswith(sk.OPTIONAL_MARKER.en, autoescape=True)
    tasks = await session.execute(
        select(
            m.SkillTask.skill_id,
            func.count().filter(required),
            func.count().filter(required & m.SkillTask.done),
        )
        .where(m.SkillTask.skill_id.in_(ids))
        .group_by(m.SkillTask.skill_id)
    )
    for skill_id, total, done in tasks:
        evidence[skill_id].tasks_total = total
        evidence[skill_id].tasks_done = done
    attempts: dict[tuple[int, str], list[tuple[int, int]]] = defaultdict(list)
    for skill_id, kind, correct, total in await session.execute(
        select(
            m.QuizAttempt.skill_id, m.QuizAttempt.kind, m.QuizAttempt.correct, m.QuizAttempt.total
        ).where(m.QuizAttempt.skill_id.in_(ids))
    ):
        attempts[(skill_id, kind)].append((correct, total))
    for (skill_id, kind), scores in attempts.items():
        setattr(evidence[skill_id], kind, t.best_score(scores))
    return evidence


async def levels(session: AsyncSession, skills: list[m.Skill]) -> dict[int, int]:
    """skill id -> current level."""
    return {i: e.level for i, e in (await _evidence(session, skills)).items()}


async def level_of(session: AsyncSession, skill: m.Skill) -> int:
    return (await _evidence(session, [skill]))[skill.id].level


async def log_level_change(session: AsyncSession, skill: m.Skill, before: int) -> None:
    """Write a level entry to the journal when an update moved the skill's level."""
    await session.flush()
    after = await level_of(session, skill)
    if after != before:
        levels = {"from": before, "to": after}
        journal.log(session, m.ACT_LEVEL, skill.title, skill_id=skill.id, **levels)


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


def quiz_size(kind: str, pool: int) -> int:
    """How many questions one attempt asks: the sample size, or the whole pool if it is smaller."""
    return min(sk.QUIZ_SIZE[kind], pool)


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


async def set_main_direction(session: AsyncSession, slug: str) -> m.Direction:
    direction = await session.scalar(
        select(m.Direction).where(m.Direction.slug == slug, ~m.Direction.is_core)
    )
    if direction is None:
        raise NotFound(f"direction {slug!r} does not exist")
    preferences = await session.get(m.Preferences, 1)
    if preferences is None:
        session.add(m.Preferences(id=1, main_direction_id=direction.id))
    else:
        preferences.main_direction_id = direction.id
    return direction


async def skill_by_slug(session: AsyncSession, slug: str) -> m.Skill:
    skill = await session.scalar(select(m.Skill).where(m.Skill.slug == slug))
    if skill is None:
        raise NotFound(f"skill {slug!r} does not exist")
    return skill


async def set_skill_task(session: AsyncSession, task_id: int, done: bool) -> m.Skill:
    task = await session.get(m.SkillTask, task_id)
    if task is None:
        raise NotFound(f"skill task {task_id} does not exist: reload the page")
    skill = await session.get(m.Skill, task.skill_id)
    assert skill is not None
    if task.done != done:
        before = await level_of(session, skill)
        task.done = done
        task.done_at = datetime.now(UTC) if done else None
        journal.log(session, m.ACT_SKILL_TASK, task.text, skill_id=skill.id, done=done)
        await log_level_change(session, skill, before)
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
    if set(answers) - {q.id for q in questions}:
        # Ids change on every `tracker import`, so a page opened before it is stale.
        raise InvalidInput("this quiz has changed since the page was opened: reload the page")
    # An attempt is a random sample of the pool: grade the questions it answered.
    size = quiz_size(kind, len(questions))
    if len(answers) < size:
        raise InvalidInput(f"answer every question: {size - len(answers)} left")
    if len(answers) > size:
        raise InvalidInput(f"a {kind} quiz has {size} questions: reload the page")
    questions = [q for q in questions if q.id in answers]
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
    before = await level_of(session, skill)
    passed = t.passed((correct, len(questions)))
    session.add(m.QuizAttempt(skill_id=skill.id, kind=kind, correct=correct, total=len(questions)))
    journal.log(
        session,
        m.ACT_QUIZ,
        skill.title,
        skill_id=skill.id,
        kind=kind,
        correct=correct,
        total=len(questions),
        passed=passed,
    )
    await log_level_change(session, skill, before)
    return QuizResult(correct, len(questions), passed, results)


def valid_url(url: str) -> bool:
    parsed = urlparse(url)
    return parsed.scheme in ("http", "https") and bool(parsed.netloc) and " " not in url


async def set_project(session: AsyncSession, slug: str, url: str, done: bool) -> m.Skill:
    skill = await skill_by_slug(session, slug)
    url = url.strip()
    if url and (len(url) > MAX_URL or not valid_url(url)):
        raise InvalidInput("the project link must be an http(s) URL")
    if done and not url:
        raise InvalidInput("a done project needs a link to the code")
    before = await level_of(session, skill)
    was_done = skill.project_done_at is not None
    skill.project_url = url or None
    if done and skill.project_done_at is None:
        skill.project_done_at = datetime.now(UTC)
    elif not done:
        skill.project_done_at = None
    if done != was_done:
        journal.log(session, m.ACT_PROJECT, skill.title, skill_id=skill.id, done=done, url=url)
    await log_level_change(session, skill, before)
    return skill


async def save_explanation(session: AsyncSession, slug: str, text: str) -> m.Skill:
    skill = await skill_by_slug(session, slug)
    if len(text) > MAX_EXPLANATION:
        raise InvalidInput(f"the explanation is longer than {MAX_EXPLANATION} characters")
    text = text.strip()
    before = await level_of(session, skill)
    changed = text != (skill.explanation or "")
    skill.explanation = text or None
    skill.explanation_at = datetime.now(UTC) if text else None
    if changed and text:
        journal.log(session, m.ACT_EXPLANATION, skill.title, skill_id=skill.id, length=len(text))
    await log_level_change(session, skill, before)
    return skill
