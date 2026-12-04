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
@pytest.mark.parametrize("url", ["/", "/plan", "/week/1", "/week/16", "/reference"])
def test_pages_render(client: TestClient, url: str, lang: str) -> None:
    client.cookies.set("lang", lang)
    response = client.get(url)
    assert response.status_code == 200
    assert f'<html lang="{lang}">' in response.text


def test_language_switch_rejects_external_redirect(client: TestClient) -> None:
    response = client.get("/lang/en?next=/plan", follow_redirects=False)
    assert response.status_code == 303
    assert response.headers["location"] == "/plan"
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


def test_time_log_is_gone(client: TestClient) -> None:
    assert client.get("/time").status_code == 404
    assert client.post("/api/time", json={"week": 1, "hours": 1}).status_code in (404, 405)
    week = client.get("/week/1").text
    assert "Planned hours: 40" in week
    assert "Actual hours" not in week
    assert "data-time-form" not in week
    assert 'href="/time"' not in client.get("/").text
    client.cookies.set("lang", "en")
    assert "<strong>40 h</strong>" in client.get("/week/1").text
    assert "Planned: 40 h" in client.get("/plan").text
    tables = {row[0] for row in sql("SELECT tablename FROM pg_tables WHERE schemaname = 'public'")}
    assert not {"time_entries", "categories"} & tables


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
    ],
)
def test_out_of_range_ids_are_422(client: TestClient, method: str, url: str, body: dict) -> None:
    assert getattr(client, method)(url, json=body).status_code == 422


def test_foreign_host_is_rejected(client: TestClient) -> None:
    assert client.get("/", headers={"Host": "evil.example"}).status_code == 400
    assert client.get("/", headers={"Host": "localhost:8000"}).status_code == 200
