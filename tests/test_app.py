import pytest
from fastapi.testclient import TestClient

from tests.conftest import sql


def first_task() -> tuple[int, str]:
    return sql(
        "SELECT t.id, t.text FROM tasks t JOIN blocks b ON b.id = t.block_id "
        "JOIN sections s ON s.id = b.section_id JOIN weeks w ON w.id = s.week_id "
        "WHERE w.number = 1 ORDER BY s.position, b.position, t.position LIMIT 1"
    )[0]


@pytest.mark.parametrize("lang", ["uk", "en"])
@pytest.mark.parametrize("url", ["/", "/plan", "/week/1", "/week/16", "/time", "/reference"])
def test_pages_render(client: TestClient, url: str, lang: str) -> None:
    client.cookies.set("lang", lang)
    response = client.get(url)
    assert response.status_code == 200
    assert f'<html lang="{lang}">' in response.text


def test_language_switch_rejects_external_redirect(client: TestClient) -> None:
    response = client.get("/lang/en?next=/time", follow_redirects=False)
    assert response.status_code == 303
    assert response.headers["location"] == "/time"
    assert "lang=en" in response.headers["set-cookie"]
    response = client.get("/lang/en?next=//evil.example", follow_redirects=False)
    assert response.headers["location"] == "/"


def test_unknown_week_is_404(client: TestClient) -> None:
    assert client.get("/week/99").status_code == 404


def test_toggle_task(client: TestClient) -> None:
    task_id, text = first_task()
    response = client.post("/api/task", json={"id": task_id, "done": True})
    assert response.status_code == 200
    progress = response.json()["progress"]
    assert progress["week-1"][0] == 1
    assert progress["plan"] == [1, 442]
    assert sql("SELECT done, done_at IS NOT NULL FROM tasks WHERE id = :id", id=task_id) == [
        (True, True)
    ]
    client.post("/api/task", json={"id": task_id, "done": False})
    assert sql("SELECT done, done_at FROM tasks WHERE id = :id", id=task_id) == [(False, None)]
    assert client.post("/api/task", json={"id": 999999, "done": True}).status_code == 404


def test_time_log_flow(client: TestClient) -> None:
    category_id = sql("SELECT id FROM categories ORDER BY position LIMIT 1")[0][0]
    entry = {
        "day": "2026-12-04",
        "week": 1,
        "hours": 2.5,
        "category_id": category_id,
        "description": "async client | retries",
    }
    assert client.post("/api/time", json=entry).status_code == 200
    assert client.post("/api/time", json={**entry, "hours": 1, "week": 2}).status_code == 200
    page = client.get("/time").text
    assert "async client | retries" in page
    assert "3.5" in page
    assert "2.5 / 40" in client.get("/plan").text

    entry_id = sql("SELECT id FROM time_entries WHERE hours = 2.5")[0][0]
    assert client.delete(f"/api/time/{entry_id}").status_code == 200
    assert sql("SELECT sum(hours) FROM time_entries") == [(1.0,)]
    assert client.delete(f"/api/time/{entry_id}").status_code == 404


@pytest.mark.parametrize(
    "patch",
    [
        {"week": 17},
        {"hours": 0},
        {"hours": 25},
        {"description": "  "},
        {"day": "nope"},
        {"category_id": 999},
        {"hours": 0.001},
        {"hours": 1.333},
        {"week": 2**40},
        {"category_id": 2**40},
    ],
)
def test_time_log_validation(client: TestClient, patch: dict) -> None:
    entry = {"day": "2026-12-04", "week": 1, "hours": 1, "description": "x"}
    assert client.post("/api/time", json={**entry, **patch}).status_code == 422
    assert sql("SELECT count(*) FROM time_entries") == [(0,)]


def test_status_competency_setting(client: TestClient) -> None:
    assert client.post("/api/week/1/status", json={"status": "Done"}).status_code == 200
    assert client.post("/api/week/1/status", json={"status": "Nope"}).status_code == 422
    assert client.post("/api/week/42/status", json={"status": "Done"}).status_code == 404
    competency_id = sql("SELECT id FROM competencies WHERE name = 'MCP'")[0][0]
    assert client.post("/api/competency", json={"id": competency_id, "score": 3}).status_code == 200
    assert client.post("/api/competency", json={"id": competency_id, "score": 9}).status_code == 422
    ok = client.post("/api/setting", json={"key": "tracker.stage", "value": "RAG"})
    assert ok.status_code == 200
    title = client.post("/api/setting", json={"key": "title", "value": "x"})
    assert title.status_code == 422

    assert sql("SELECT status FROM weeks WHERE number = 1") == [("Done",)]
    assert sql("SELECT current FROM competencies WHERE name = 'MCP'") == [(3,)]
    assert sql("SELECT value FROM settings WHERE key = 'tracker.stage'") == [("RAG",)]
    reference = client.get("/reference").text
    assert "1 / 16" in reference
    assert "RAG" in reference


def test_review_save_and_delete(client: TestClient) -> None:
    assert "Weekly Review — Week 3" in client.get("/week/3").text
    body = {"text": "## Week 3\n\n- learned **a lot**"}
    assert client.post("/api/review/3", json=body).status_code == 200
    assert "<strong>a lot</strong>" in client.get("/week/3").text
    assert client.post("/api/review/3", json={"text": "  "}).status_code == 200
    assert sql("SELECT count(*) FROM reviews") == [(0,)]
    assert client.post("/api/review/42", json={"text": "x"}).status_code == 404


BIG = 2**40


@pytest.mark.parametrize(
    ("method", "url", "body"),
    [
        ("post", "/api/task", {"id": BIG, "done": True}),
        ("post", "/api/competency", {"id": BIG, "score": 1}),
        ("post", f"/api/week/{BIG}/status", {"status": "Done"}),
        ("post", f"/api/review/{BIG}", {"text": "x"}),
        ("delete", f"/api/time/{BIG}", None),
    ],
)
def test_out_of_range_ids_are_422(client: TestClient, method: str, url: str, body: dict) -> None:
    kwargs = {"json": body} if body is not None else {}
    assert getattr(client, method)(url, **kwargs).status_code == 422


def test_hours_keep_two_decimals(client: TestClient) -> None:
    entry = {"day": "2026-12-04", "week": 1, "hours": 1.25, "description": "x"}
    assert client.post("/api/time", json=entry).status_code == 200
    assert sql("SELECT hours FROM time_entries") == [(1.25,)]


def test_foreign_host_is_rejected(client: TestClient) -> None:
    assert client.get("/", headers={"Host": "evil.example"}).status_code == 400
    assert client.get("/", headers={"Host": "localhost:8000"}).status_code == 200
