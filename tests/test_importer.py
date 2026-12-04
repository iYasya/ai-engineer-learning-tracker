from pathlib import Path

import pytest

from tests.conftest import run_in_db, sql
from tracker.cli import DEFAULT_ROADMAP
from tracker.importer import ImportFailed, import_roadmap


def count(table: str) -> int:
    return sql(f"SELECT count(*) FROM {table}")[0][0]


def test_import_loads_plan_and_reference(db: str) -> None:
    assert count("stages") == 8
    assert count("weeks") == 16
    assert count("competencies") == 10
    assert count("score_levels") == 5
    assert sql("SELECT sum(plan_hours) FROM weeks")[0][0] == 640
    assert sql("SELECT checkpoint FROM weeks WHERE number = 16")[0][0]
    # 442 plan tasks + 14 Definition of Done + 6 "how to use" items
    assert count("tasks") == 462
    assert sql("SELECT count(*) FROM sections WHERE role = 'dod'")[0][0] == 1
    kinds = {row[0] for row in sql("SELECT DISTINCT kind FROM blocks")}
    assert {"tracker", "competencies", "tasks", "table", "code"} <= kinds
    settings = dict(sql("SELECT key, value FROM settings"))
    assert settings["title"] == "AI Engineer Learning Roadmap"
    assert "Weekly Review" in settings["review_template"]
    assert settings["tracker.stage"] == "Python fundamentals"


def test_reimport_keeps_progress(db: str) -> None:
    task_id, text = sql("SELECT id, text FROM tasks ORDER BY id LIMIT 1")[0]
    sql("UPDATE tasks SET done = true, done_at = now() WHERE id = :id", id=task_id)
    sql("UPDATE weeks SET status = 'Done' WHERE number = 1")
    sql("UPDATE competencies SET current = 4 WHERE name = 'RAG'")
    sql("UPDATE settings SET value = 'RAG' WHERE key = 'tracker.stage'")

    summary = run_in_db(lambda session: import_roadmap(session, DEFAULT_ROADMAP))

    assert summary.tasks == summary.tasks_kept == 462
    assert sql("SELECT done FROM tasks WHERE text = :t", t=text) == [(True,)]
    assert sql("SELECT count(*) FROM tasks WHERE done")[0][0] == 1
    assert sql("SELECT status FROM weeks WHERE number = 1")[0][0] == "Done"
    assert sql("SELECT current FROM competencies WHERE name = 'RAG'")[0][0] == 4
    assert sql("SELECT value FROM settings WHERE key = 'tracker.stage'")[0][0] == "RAG"


def test_reimport_picks_up_content_changes(db: str, tmp_path: Path) -> None:
    changed = DEFAULT_ROADMAP.read_text(encoding="utf-8").replace(
        "-   [ ] Context managers.", "-   [ ] Context managers and contextlib."
    )
    path = tmp_path / "roadmap.md"
    path.write_text(changed, encoding="utf-8")
    summary = run_in_db(lambda session: import_roadmap(session, path))
    assert summary.tasks_kept == 461
    assert sql("SELECT count(*) FROM tasks WHERE text = 'Context managers and contextlib.'") == [
        (1,)
    ]


def test_reimport_refuses_to_drop_a_week_with_a_review(db: str, tmp_path: Path) -> None:
    sql("INSERT INTO reviews (week_id, text) SELECT id, 'x' FROM weeks WHERE number = 16")
    text = DEFAULT_ROADMAP.read_text(encoding="utf-8")
    path = tmp_path / "roadmap.md"
    path.write_text(text[: text.index("## Тиждень 16")], encoding="utf-8")
    with pytest.raises(ImportFailed, match="review"):
        run_in_db(lambda session: import_roadmap(session, path))


def test_reimport_drops_an_unreviewed_week(db: str, tmp_path: Path) -> None:
    text = DEFAULT_ROADMAP.read_text(encoding="utf-8")
    path = tmp_path / "roadmap.md"
    path.write_text(text[: text.index("## Тиждень 16")], encoding="utf-8")
    run_in_db(lambda session: import_roadmap(session, path))
    assert count("weeks") == 15


def _write(tmp_path: Path, old: str, new: str) -> Path:
    text = DEFAULT_ROADMAP.read_text(encoding="utf-8")
    assert old in text
    path = tmp_path / "roadmap.md"
    path.write_text(text.replace(old, new, 1), encoding="utf-8")
    return path


def _rename_row(tmp_path: Path, name: str, new: str, tail: str) -> Path:
    """Rename a row of a pandoc simple table, keeping the column alignment."""
    width = len(name) + len(tail) - len(tail.lstrip())
    return _write(tmp_path, f"\n  {name}{tail}", f"\n  {new.ljust(width)}{tail.lstrip()}")


def test_reimport_warns_about_a_removed_competency(db: str, tmp_path: Path) -> None:
    sql("UPDATE competencies SET current = 4 WHERE name = 'RAG'")
    path = _rename_row(tmp_path, "RAG", "Retrieval", " " * 44 + "0")
    summary = run_in_db(lambda session: import_roadmap(session, path))
    assert summary.warnings == ["competency 'RAG' was removed; its score was 4"]


def test_import_refuses_to_drop_plan_content(db: str, tmp_path: Path) -> None:
    path = _write(tmp_path, "## Тиждень 16", "#### Orphan\n\n-   [ ] Lost task.\n\n## Тиждень 16")
    with pytest.raises(ImportFailed, match="would be lost"):
        run_in_db(lambda session: import_roadmap(session, path))
