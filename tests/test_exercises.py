from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from tracker.app import create_app
from tracker.exercises import DEFAULT_REPO_URL, Exercises


def test_no_link_without_a_local_clone() -> None:
    assert Exercises().project_url("python") is None


def test_link_only_for_existing_project_folder(tmp_path: Path) -> None:
    (tmp_path / "python" / "l3-project").mkdir(parents=True)
    (tmp_path / "llm-apis" / "l2-tasks").mkdir(parents=True)
    exercises = Exercises(tmp_path, "https://example.com/repo/tree/main/")
    assert exercises.project_url("python") == "https://example.com/repo/tree/main/python/l3-project"
    assert exercises.project_url("llm-apis") is None
    assert exercises.project_url("nope") is None


def test_from_env(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.delenv("EXERCISES_DIR", raising=False)
    monkeypatch.delenv("EXERCISES_REPO_URL", raising=False)
    assert Exercises.from_env() == Exercises()
    monkeypatch.setenv("EXERCISES_DIR", str(tmp_path))
    monkeypatch.setenv("EXERCISES_REPO_URL", "https://example.com/x")
    assert Exercises.from_env() == Exercises(tmp_path, "https://example.com/x")
    assert Exercises().repo_url == DEFAULT_REPO_URL


def test_skill_page_links_the_project(db: str, tmp_path: Path) -> None:
    (tmp_path / "python" / "l3-project").mkdir(parents=True)
    app = create_app(db, exercises=Exercises(tmp_path, "https://example.com/ex"))
    with TestClient(app, base_url="http://127.0.0.1") as client:
        page = client.get("/skill/python").text
        assert 'href="https://example.com/ex/python/l3-project"' in page
        assert "https://example.com/ex" not in client.get("/skill/llm-apis").text


def test_skill_page_without_exercises(client: TestClient) -> None:
    assert "l3-project" not in client.get("/skill/python").text
