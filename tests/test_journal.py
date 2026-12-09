from collections import Counter
from datetime import UTC, date, datetime, timedelta
from types import SimpleNamespace

from tracker import journal as jr
from tracker import models as m

WEDNESDAY = date(2026, 12, 9)


def days(*offsets: int) -> list[date]:
    return [WEDNESDAY - timedelta(days=o) for o in offsets]


def test_streaks() -> None:
    assert jr.streaks([], WEDNESDAY) == jr.Streaks(0, 0)
    assert jr.streaks(days(0, 1, 2, 5, 6), WEDNESDAY) == jr.Streaks(3, 3)
    # An empty today does not break a streak that ran up to yesterday.
    assert jr.streaks(days(1, 2), WEDNESDAY) == jr.Streaks(2, 2)
    # A gap of two days does.
    assert jr.streaks(days(2, 3, 10, 11, 12, 13), WEDNESDAY) == jr.Streaks(0, 4)


def test_heatmap() -> None:
    per_day = Counter({WEDNESDAY: 8, WEDNESDAY - timedelta(days=1): 1, date(2020, 1, 1): 99})
    columns = jr.heatmap(per_day, WEDNESDAY, weeks=2)
    assert len(columns) == 2
    assert [len(c) for c in columns] == [7, 3]  # the last column stops at today
    assert columns[0][0].day == date(2026, 11, 30) and columns[0][0].day.weekday() == 0
    last = columns[1]
    assert [c.count for c in last] == [0, 1, 8]
    # Levels scale to the busiest day in range, not to an old peak.
    assert [c.level for c in last] == [0, 1, 4]


def entry(kind: str, at: datetime, skill_id: int | None = None, /, **data: object) -> m.Activity:
    return m.Activity(
        kind=kind, subject={"uk": "x", "en": "x"}, skill_id=skill_id, data=data, at=at
    )


def test_counts_only_work_done() -> None:
    now = datetime.now(UTC)
    assert jr.counts(entry(m.ACT_SKILL_TASK, now, done=True))
    assert not jr.counts(entry(m.ACT_SKILL_TASK, now, done=False))
    assert jr.counts(entry(m.ACT_LEVEL, now, **{"from": 1, "to": 2}))
    assert not jr.counts(entry(m.ACT_LEVEL, now, **{"from": 2, "to": 1}))
    assert not jr.counts(entry(m.ACT_PORTFOLIO_REPO, now, url=""))
    assert jr.counts(entry(m.ACT_QUIZ, now, kind="basic", correct=0, total=5, passed=False))


def test_build_stats() -> None:
    noon = datetime(2026, 12, 9, 12, tzinfo=UTC).astimezone()
    today = jr.local_day(noon)
    core = SimpleNamespace(id=1)
    demo = SimpleNamespace(id=2)
    entries = [
        entry(m.ACT_QUIZ, noon, 10, kind="basic", correct=4, total=5, passed=True),
        entry(m.ACT_LEVEL, noon, 10, **{"from": 0, "to": 1}),
        entry(m.ACT_SKILL_TASK, noon, 20, done=True),
        entry(m.ACT_SKILL_TASK, noon, 20, done=False),
        entry(
            m.ACT_QUIZ, noon - timedelta(days=7), 20, kind="basic", correct=1, total=5, passed=False
        ),
        entry(m.ACT_SKILL_TASK, noon - timedelta(days=40), 20, done=True),
    ]
    stats = jr.build_stats(entries, [today], {10: core, 20: demo}, today)
    assert stats.this_week == 4  # 3 work entries + 1 note
    assert stats.last_week == 1
    assert stats.active_days_30 == 2
    assert stats.tasks_30 == 1 and stats.levels_30 == 1
    assert (stats.quizzes, stats.quizzes_passed, stats.quiz_average) == (2, 1, 50)
    assert stats.notes == 1
    assert stats.streaks == jr.Streaks(1, 1)
    assert stats.top_directions == [(core, 2), (demo, 2)]


def test_feed_is_newest_first_and_limited() -> None:
    now = datetime.now(UTC)
    entries = [entry(m.ACT_QUIZ, now - timedelta(hours=h)) for h in (3, 1)]
    note = m.JournalNote(text="n", skills=[], created_at=now - timedelta(hours=2))
    items = jr.feed(entries, [note])
    assert [i.at for i in items] == [now - timedelta(hours=h) for h in (1, 2, 3)]
    assert items[1].note is note and items[0].activity is entries[1]
    assert len(jr.feed(entries, [note], limit=2)) == 2


def test_feed_breaks_ties_by_id() -> None:
    now = datetime.now(UTC)
    quiz, level = entry(m.ACT_QUIZ, now), entry(m.ACT_LEVEL, now)
    quiz.id, level.id = 1, 2
    assert [i.activity for i in jr.feed([quiz, level], [])] == [level, quiz]
