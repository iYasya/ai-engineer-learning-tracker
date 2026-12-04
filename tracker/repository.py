"""Queries and progress updates used by the web app."""

from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import UTC, date, datetime

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from tracker import models as m

DONE = "Done"
IN_PROGRESS = "In progress"


class NotFound(LookupError):
    pass


class InvalidInput(ValueError):
    """A request value the API rejects with 422."""


def format_hours(hours: float) -> str:
    return f"{hours:.2f}".rstrip("0").rstrip(".")


@dataclass
class Overview:
    """Everything the shared page chrome and the dashboard need."""

    settings: dict[str, str]
    stages: list[m.Stage]
    weeks: list[m.Week]
    hours_by_week: dict[int, float]
    progress: dict[str, tuple[int, int]]
    competencies: list[m.Competency]
    score_levels: list[m.ScoreLevel]
    categories: list[m.Category]
    _by_number: dict[int, m.Week] = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self._by_number = {w.number: w for w in self.weeks}

    @property
    def title(self) -> str:
        return self.settings.get(m.SETTING_TITLE, "")

    @property
    def subtitle(self) -> str:
        return self.settings.get(m.SETTING_SUBTITLE, "")

    def week(self, number: int) -> m.Week | None:
        return self._by_number.get(number)

    def stage_of(self, week: m.Week) -> m.Stage | None:
        return next((s for s in self.stages if s.id == week.stage_id), None)

    def hours(self, week: m.Week) -> float:
        return self.hours_by_week.get(week.id, 0.0)

    @property
    def planned_hours(self) -> float:
        return sum(w.plan_hours for w in self.weeks)

    @property
    def total_hours(self) -> float:
        return sum(self.hours_by_week.values())

    @property
    def max_week_hours(self) -> float:
        """Scale for the hours chart: the largest planned or logged week."""
        return max([1.0, *(w.plan_hours for w in self.weeks), *self.hours_by_week.values()])

    @property
    def weeks_done(self) -> int:
        return sum(1 for w in self.weeks if w.status == DONE)

    @property
    def current_week(self) -> m.Week | None:
        for week in self.weeks:
            if week.status == IN_PROGRESS:
                return week
        for week in self.weeks:
            if week.status != DONE:
                return week
        return self.weeks[-1] if self.weeks else None


async def load_progress(session: AsyncSession, weeks: list[m.Week], stages: list[m.Stage]):
    """Done/total task counters keyed like the page elements that display them."""
    rows = await session.execute(
        select(
            m.Section.id,
            m.Section.week_id,
            m.Section.role,
            func.count(m.Task.id),
            func.count(m.Task.id).filter(m.Task.done),
        )
        .join(m.Block, m.Block.section_id == m.Section.id)
        .join(m.Task, m.Task.block_id == m.Block.id)
        .group_by(m.Section.id)
    )
    week_number = {w.id: w.number for w in weeks}
    stage_of_week = {w.number: w.stage_id for w in weeks}
    stage_number = {s.id: s.number for s in stages}
    totals: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    for week in weeks:
        totals[f"week-{week.number}"]
    for stage in stages:
        totals[f"stage-{stage.number}"]
    totals["plan"]
    totals["dod"]
    for section_id, week_id, role, total, done in rows:
        keys = [f"section-{section_id}"]
        if week_id is not None:
            number = week_number[week_id]
            keys += [f"week-{number}", "plan"]
            stage_id = stage_of_week[number]
            if stage_id in stage_number:
                keys.append(f"stage-{stage_number[stage_id]}")
        if role == m.ROLE_DOD:
            keys.append("dod")
        for key in keys:
            totals[key][0] += done
            totals[key][1] += total
    return {key: (done, total) for key, (done, total) in totals.items()}


async def load_overview(session: AsyncSession) -> Overview:
    settings = {s.key: s.value for s in (await session.scalars(select(m.Setting))).all()}
    stages = list(
        (
            await session.scalars(
                select(m.Stage).options(selectinload(m.Stage.weeks)).order_by(m.Stage.number)
            )
        ).all()
    )
    weeks = list((await session.scalars(select(m.Week).order_by(m.Week.number))).all())
    hours = dict(
        (
            await session.execute(
                select(m.TimeEntry.week_id, func.sum(m.TimeEntry.hours)).group_by(
                    m.TimeEntry.week_id
                )
            )
        ).all()
    )
    return Overview(
        settings=settings,
        stages=stages,
        weeks=weeks,
        hours_by_week={k: float(v) for k, v in hours.items()},
        progress=await load_progress(session, weeks, stages),
        competencies=list(
            (await session.scalars(select(m.Competency).order_by(m.Competency.position))).all()
        ),
        score_levels=list(
            (await session.scalars(select(m.ScoreLevel).order_by(m.ScoreLevel.level))).all()
        ),
        categories=list(
            (await session.scalars(select(m.Category).order_by(m.Category.position))).all()
        ),
    )


async def load_sections(session: AsyncSession, week: m.Week | None) -> list[m.Section]:
    """Sections of a week, or the reference sections when week is None."""
    query = (
        select(m.Section)
        .options(selectinload(m.Section.blocks).selectinload(m.Block.tasks))
        .order_by(m.Section.position)
    )
    if week is None:
        query = query.where(m.Section.week_id.is_(None))
    else:
        query = query.where(m.Section.week_id == week.id)
    return list((await session.scalars(query)).all())


async def load_entries(session: AsyncSession, week: m.Week | None = None) -> list[m.TimeEntry]:
    query = (
        select(m.TimeEntry)
        .options(selectinload(m.TimeEntry.week), selectinload(m.TimeEntry.category))
        .order_by(m.TimeEntry.day.desc(), m.TimeEntry.id.desc())
    )
    if week is not None:
        query = query.where(m.TimeEntry.week_id == week.id)
    return list((await session.scalars(query)).all())


async def load_review(session: AsyncSession, week: m.Week) -> str | None:
    review = await session.get(m.Review, week.id)
    return review.text if review else None


def review_draft(template: str, week: m.Week, hours: float) -> str:
    """The weekly review template from the roadmap, pre-filled for this week."""
    text = template.replace("Week N", f"Week {week.number}")
    for label, value in (
        ("Planned hours", format_hours(week.plan_hours)),
        ("Actual hours", format_hours(hours)),
        ("Status", week.status),
    ):
        text = re.sub(rf"(?m)^- {label}:.*$", f"- {label}: {value}", text)
    return text.rstrip() + "\n"


# --- updates -----------------------------------------------------------------


async def _week(session: AsyncSession, number: int) -> m.Week:
    week = await session.scalar(select(m.Week).where(m.Week.number == number))
    if week is None:
        raise NotFound(f"week {number} does not exist")
    return week


async def set_task(session: AsyncSession, task_id: int, done: bool) -> None:
    task = await session.get(m.Task, task_id)
    if task is None:
        raise NotFound(f"task {task_id} does not exist")
    if task.done != done:
        task.done = done
        task.done_at = datetime.now(UTC) if done else None


async def set_week_status(session: AsyncSession, number: int, status: str) -> None:
    if status not in m.STATUSES:
        raise InvalidInput(f"unknown status {status!r}")
    week = await _week(session, number)
    if week.status != status:
        week.status = status
        week.status_changed_at = datetime.now(UTC)


async def set_competency(session: AsyncSession, competency_id: int, score: int) -> None:
    if not 0 <= score <= m.MAX_SCORE:
        raise InvalidInput(f"score must be between 0 and {m.MAX_SCORE}")
    competency = await session.get(m.Competency, competency_id)
    if competency is None:
        raise NotFound(f"competency {competency_id} does not exist")
    competency.current = score


async def set_setting(session: AsyncSession, key: str, value: str) -> None:
    if key not in m.EDITABLE_SETTINGS:
        raise InvalidInput(f"{key!r} cannot be edited")
    value = " ".join(value.split())
    if not value:
        raise InvalidInput("value must not be empty")
    setting = await session.get(m.Setting, key)
    if setting is None:
        session.add(m.Setting(key=key, value=value))
    else:
        setting.value = value


async def add_entry(
    session: AsyncSession,
    *,
    day: date,
    week_number: int,
    hours: float,
    category_id: int | None,
    description: str,
) -> m.TimeEntry:
    week = await _week(session, week_number)
    if category_id is not None and await session.get(m.Category, category_id) is None:
        raise NotFound(f"category {category_id} does not exist")
    entry = m.TimeEntry(
        day=day,
        week_id=week.id,
        hours=hours,
        category_id=category_id,
        description=" ".join(description.split()),
    )
    session.add(entry)
    return entry


async def delete_entry(session: AsyncSession, entry_id: int) -> None:
    entry = await session.get(m.TimeEntry, entry_id)
    if entry is None:
        raise NotFound(f"time entry {entry_id} does not exist")
    await session.delete(entry)


async def save_review(session: AsyncSession, week_number: int, text: str) -> None:
    week = await _week(session, week_number)
    review = await session.get(m.Review, week.id)
    if not text.strip():
        if review is not None:
            await session.delete(review)
    elif review is None:
        session.add(m.Review(week_id=week.id, text=text.rstrip() + "\n"))
    else:
        review.text = text.rstrip() + "\n"
