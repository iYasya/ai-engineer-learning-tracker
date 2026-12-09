"""The journal: an activity log the app writes on every progress change, notes
written by hand, and statistics built from both."""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass, field
from datetime import UTC, date, datetime, timedelta
from typing import Any

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from tracker import models as m
from tracker.errors import InvalidInput, NotFound

MAX_NOTE = 20_000
HEATMAP_WEEKS = 26
FEED_LIMIT = 100


def log(
    session: AsyncSession,
    kind: str,
    subject: dict[str, str],
    /,
    *,
    skill_id: int | None = None,
    project_id: int | None = None,
    **data: Any,
) -> None:
    """Positional-only kind and subject leave `kind` free as a data key (the quiz kind)."""
    session.add(
        m.Activity(kind=kind, subject=subject, skill_id=skill_id, project_id=project_id, data=data)
    )


def counts(entry: m.Activity) -> bool:
    """Whether an entry is work done: unchecking a task or dropping a level is not."""
    if entry.kind in (m.ACT_SKILL_TASK, m.ACT_PROJECT, m.ACT_PORTFOLIO_ITEM):
        return bool(entry.data.get("done"))
    if entry.kind == m.ACT_LEVEL:
        return entry.data.get("to", 0) > entry.data.get("from", 0)
    if entry.kind == m.ACT_PORTFOLIO_REPO:
        return bool(entry.data.get("url"))
    return True


def local_day(moment: datetime) -> date:
    """The calendar day of a timestamp in the machine's time zone."""
    return moment.astimezone().date()


def today() -> date:
    return datetime.now(UTC).astimezone().date()


# --- statistics (pure) ----------------------------------------------------------------


@dataclass
class Streaks:
    current: int
    longest: int


def streaks(days: Iterable[date], now: date) -> Streaks:
    """Consecutive active days. The current streak survives a still-empty today."""
    active = set(days)
    longest = run = 0
    previous: date | None = None
    for day in sorted(active):
        run = run + 1 if previous and day - previous == timedelta(days=1) else 1
        longest = max(longest, run)
        previous = day
    start = now if now in active else now - timedelta(days=1)
    current = 0
    while start - timedelta(days=current) in active:
        current += 1
    return Streaks(current, longest)


@dataclass
class HeatCell:
    day: date
    count: int
    level: int  # 0-4, for the colour


def heatmap(per_day: Counter[date], now: date, weeks: int = HEATMAP_WEEKS) -> list[list[HeatCell]]:
    """Columns of Monday-to-Sunday cells, oldest first; the last column holds today."""
    monday = now - timedelta(days=now.weekday())
    first = monday - timedelta(weeks=weeks - 1)
    peak = max((per_day[d] for d in per_day if first <= d <= now), default=0)
    columns = []
    for week in range(weeks):
        column = []
        for weekday in range(7):
            day = first + timedelta(weeks=week, days=weekday)
            if day > now:
                break
            count = per_day.get(day, 0)
            level = 0 if not count else min(4, 1 + (3 * count) // max(peak, 1))
            column.append(HeatCell(day, count, level))
        columns.append(column)
    return columns


@dataclass
class Stats:
    streaks: Streaks
    heatmap: list[list[HeatCell]]
    this_week: int  # work entries and notes since Monday
    last_week: int
    active_days_30: int
    tasks_30: int
    levels_30: int  # levels gained
    quizzes: int
    quizzes_passed: int
    quiz_average: int  # percent, over all attempts
    notes: int
    top_directions: list[tuple[Any, int]] = field(default_factory=list)  # (direction, entries)


def build_stats(
    entries: list[m.Activity],
    note_days: list[date],
    owner_of: dict[int, Any],
    now: date,
) -> Stats:
    """entries: the whole activity log; owner_of: skill id -> its direction."""
    work = [e for e in entries if counts(e)]
    per_day: Counter[date] = Counter(local_day(e.at) for e in work)
    per_day.update(note_days)
    monday = now - timedelta(days=now.weekday())
    month_ago = now - timedelta(days=29)

    def in_range(day: date, start: date, end: date) -> bool:
        return start <= day <= end

    recent = [e for e in work if local_day(e.at) >= month_ago]
    quizzes = [e for e in entries if e.kind == m.ACT_QUIZ]
    scores = [e.data["correct"] / e.data["total"] for e in quizzes if e.data.get("total")]
    directions: Counter[int] = Counter()
    by_id: dict[int, Any] = {}
    for entry in recent:
        owner = owner_of.get(entry.skill_id) if entry.skill_id else None
        if owner is not None:
            directions[owner.id] += 1
            by_id[owner.id] = owner
    return Stats(
        streaks=streaks(per_day, now),
        heatmap=heatmap(per_day, now),
        this_week=sum(n for d, n in per_day.items() if in_range(d, monday, now)),
        last_week=sum(
            n
            for d, n in per_day.items()
            if in_range(d, monday - timedelta(days=7), monday - timedelta(days=1))
        ),
        active_days_30=sum(1 for d in per_day if in_range(d, month_ago, now)),
        tasks_30=sum(1 for e in recent if e.kind == m.ACT_SKILL_TASK),
        levels_30=sum(e.data["to"] - e.data["from"] for e in recent if e.kind == m.ACT_LEVEL),
        quizzes=len(quizzes),
        quizzes_passed=sum(1 for e in quizzes if e.data.get("passed")),
        quiz_average=round(100 * sum(scores) / len(scores)) if scores else 0,
        notes=len(note_days),
        top_directions=[(by_id[i], n) for i, n in directions.most_common(3)],
    )


# --- queries ------------------------------------------------------------------------


async def load_activity(session: AsyncSession) -> list[m.Activity]:
    return list(
        (await session.scalars(select(m.Activity).order_by(m.Activity.at, m.Activity.id))).all()
    )


async def load_notes(session: AsyncSession) -> list[m.JournalNote]:
    return list(
        (
            await session.scalars(
                select(m.JournalNote).order_by(m.JournalNote.created_at, m.JournalNote.id)
            )
        ).all()
    )


@dataclass
class FeedItem:
    at: datetime
    activity: m.Activity | None = None
    note: m.JournalNote | None = None


def feed(
    entries: list[m.Activity], notes: list[m.JournalNote], limit: int = FEED_LIMIT
) -> list[FeedItem]:
    """Activity and notes merged, newest first."""
    items = [FeedItem(e.at, activity=e) for e in entries]
    items += [FeedItem(n.created_at, note=n) for n in notes]
    # Entries of one request share `at` (the transaction time): the id breaks the tie.
    items.sort(key=lambda item: (item.at, item.activity.id if item.activity else 0), reverse=True)
    return items[:limit]


# --- notes --------------------------------------------------------------------------


def _clean_note(text: str, skills: list[str], known: set[str]) -> tuple[str, list[str]]:
    text = text.strip()
    if not text:
        raise InvalidInput("a note needs text")
    if len(text) > MAX_NOTE:
        raise InvalidInput(f"a note is longer than {MAX_NOTE} characters")
    unknown = [s for s in skills if s not in known]
    if unknown:
        raise InvalidInput(f"unknown skill {unknown[0]!r}")
    return text, list(dict.fromkeys(skills))


async def _known_skills(session: AsyncSession) -> set[str]:
    return set((await session.scalars(select(m.Skill.slug))).all())


async def add_note(session: AsyncSession, text: str, skills: list[str]) -> m.JournalNote:
    text, skills = _clean_note(text, skills, await _known_skills(session))
    note = m.JournalNote(text=text, skills=skills)
    session.add(note)
    await session.flush()
    return note


async def update_note(
    session: AsyncSession, note_id: int, text: str, skills: list[str]
) -> m.JournalNote:
    note = await session.get(m.JournalNote, note_id)
    if note is None:
        raise NotFound(f"note {note_id} does not exist")
    note.text, note.skills = _clean_note(text, skills, await _known_skills(session))
    return note


async def delete_note(session: AsyncSession, note_id: int) -> None:
    note = await session.get(m.JournalNote, note_id)
    if note is None:
        raise NotFound(f"note {note_id} does not exist")
    await session.delete(note)
