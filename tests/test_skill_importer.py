from pathlib import Path

from tests.conftest import FIXTURE_SKILLS, run_in_db, sql
from tracker.skill_importer import import_skills


def count(table: str) -> int:
    return sql(f"SELECT count(*) FROM {table}")[0][0]


def test_import_loads_the_tree(db: str) -> None:
    assert sql("SELECT slug, is_core FROM directions ORDER BY position") == [
        ("core", True),
        ("demo", False),
    ]
    assert count("skills") == 3
    assert count("direction_targets") == 3
    assert count("skill_prerequisites") == 3
    assert count("skill_tasks") == 6
    assert count("quiz_questions") == 24
    title = sql("SELECT title FROM skills WHERE slug = 'llm-basics'")[0][0]
    assert title == {"uk": "Основи LLM", "en": "LLM basics"}


def _copy(tmp_path: Path, replace: tuple[str, str, str] | None = None) -> Path:
    for path in FIXTURE_SKILLS.glob("*.md"):
        text = path.read_text(encoding="utf-8")
        if replace and path.name == replace[0]:
            assert replace[1] in text
            text = text.replace(replace[1], replace[2])
        (tmp_path / path.name).write_text(text, encoding="utf-8")
    return tmp_path


def test_reimport_keeps_progress(db: str, tmp_path: Path) -> None:
    sql("UPDATE skill_tasks SET done = true, done_at = now()")
    sql(
        "UPDATE skills SET project_url = 'https://github.com/x/y', project_done_at = now(), "
        "explanation = 'text' WHERE slug = 'python'"
    )
    sql(
        "INSERT INTO quiz_attempts (skill_id, kind, correct, total) "
        "SELECT id, 'basic', 5, 5 FROM skills WHERE slug = 'python'"
    )
    # Rewording one task drops only that task's state.
    path = _copy(tmp_path, ("core.md", "Перша задача python.", "Перша задача python, нова."))
    summary = run_in_db(lambda session: import_skills(session, path))
    assert summary.tasks == 6 and summary.tasks_kept == 5
    assert sql("SELECT count(*) FROM skill_tasks WHERE done")[0][0] == 5
    assert count("quiz_attempts") == 1
    assert sql("SELECT project_url, explanation FROM skills WHERE slug = 'python'") == [
        ("https://github.com/x/y", "text")
    ]
    assert summary.warnings == []


def test_removed_skill_with_progress_is_reported(db: str, tmp_path: Path) -> None:
    sql(
        "UPDATE skill_tasks SET done = true FROM skills "
        "WHERE skills.id = skill_id AND slug = 'llm-apis'"
    )
    path = _copy(tmp_path)
    text = (path / "demo.md").read_text(encoding="utf-8")
    text = text[: text.index("## Skill: llm-apis")].replace("| llm-apis | 3 | 4 |\n", "")
    (path / "demo.md").write_text(text, encoding="utf-8")
    summary = run_in_db(lambda session: import_skills(session, path))
    assert summary.warnings == ["skill 'llm-apis' was removed together with 2 done tasks"]
    assert count("skills") == 2


def test_removed_direction_is_deleted(db: str, tmp_path: Path) -> None:
    path = _copy(tmp_path)
    extra = (path / "demo.md").read_text(encoding="utf-8")
    extra = extra.replace("llm-apis", "extra-apis").replace("order: 1", "order: 2")
    (path / "extra.md").write_text(extra, encoding="utf-8")
    run_in_db(lambda session: import_skills(session, path))
    assert count("directions") == 3 and count("skills") == 4
    (path / "extra.md").unlink()
    summary = run_in_db(lambda session: import_skills(session, path))
    assert sql("SELECT slug FROM directions ORDER BY position") == [("core",), ("demo",)]
    assert count("skills") == 3
    assert count("direction_targets") == 3
    assert summary.warnings == []


def test_skill_moved_to_another_file_keeps_progress(db: str, tmp_path: Path) -> None:
    sql(
        "UPDATE skill_tasks SET done = true FROM skills "
        "WHERE skills.id = skill_id AND slug = 'llm-apis'"
    )
    sql("UPDATE skills SET explanation = 'kept' WHERE slug = 'llm-apis'")
    path = _copy(tmp_path)
    demo = (path / "demo.md").read_text(encoding="utf-8")
    start = demo.index("## Skill: llm-apis")
    (path / "demo.md").write_text(demo[:start], encoding="utf-8")
    core = (path / "core.md").read_text(encoding="utf-8")
    (path / "core.md").write_text(core.rstrip() + "\n\n" + demo[start:], encoding="utf-8")
    summary = run_in_db(lambda session: import_skills(session, path))
    assert summary.warnings == []
    assert sql(
        "SELECT d.slug, s.explanation FROM skills s JOIN directions d ON d.id = s.direction_id "
        "WHERE s.slug = 'llm-apis'"
    ) == [("core", "kept")]
    assert sql(
        "SELECT count(*) FROM skill_tasks t JOIN skills s ON s.id = t.skill_id "
        "WHERE s.slug = 'llm-apis' AND t.done"
    ) == [(2,)]


def test_reimport_logs_level_changes(db: str, tmp_path: Path) -> None:
    # python at L2: basic quiz passed and both tasks done.
    sql(
        "INSERT INTO quiz_attempts (skill_id, kind, correct, total) "
        "SELECT id, 'basic', 5, 5 FROM skills WHERE slug = 'python'"
    )
    sql(
        "UPDATE skill_tasks SET done = true, done_at = now() "
        "WHERE skill_id = (SELECT id FROM skills WHERE slug = 'python')"
    )
    added = _copy(
        tmp_path,
        ("core.md", "- Second task python.\n", "- Second task python.\n- Third task python.\n"),
    )
    run_in_db(lambda session: import_skills(session, added))
    assert sql("SELECT kind, data FROM activity") == [("level", {"from": 2, "to": 1})]
    # An unchanged re-import logs nothing.
    run_in_db(lambda session: import_skills(session, added))
    assert sql("SELECT count(*) FROM activity") == [(1,)]
