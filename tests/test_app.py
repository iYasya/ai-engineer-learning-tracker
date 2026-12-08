import re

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
@pytest.mark.parametrize(
    "url",
    [
        "/",
        "/plan",
        "/week/1",
        "/week/16",
        "/reference",
        "/tree",
        "/tree/demo",
        "/skill/python",
        "/skill/llm-apis",
        "/skill/python/quiz/basic",
        "/skill/python/quiz/advanced",
    ],
)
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


def test_status_and_setting(client: TestClient) -> None:
    assert client.post("/api/week/1/status", json={"status": "Done"}).status_code == 200
    assert client.post("/api/week/1/status", json={"status": "Nope"}).status_code == 422
    assert client.post("/api/week/42/status", json={"status": "Done"}).status_code == 404
    assert client.post("/api/competency", json={"id": 1, "score": 3}).status_code == 404
    ok = client.post("/api/setting", json={"key": "tracker.stage", "value": "RAG"})
    assert ok.status_code == 200
    title = client.post("/api/setting", json={"key": "title", "value": "x"})
    assert title.status_code == 422

    assert sql("SELECT status FROM weeks WHERE number = 1") == [("Done",)]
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
        ("post", "/api/skill-task", {"id": BIG, "done": True}),
        ("post", f"/api/week/{BIG}/status", {"status": "Done"}),
        ("post", f"/api/review/{BIG}", {"text": "x"}),
    ],
)
def test_out_of_range_ids_are_422(client: TestClient, method: str, url: str, body: dict) -> None:
    assert getattr(client, method)(url, json=body).status_code == 422


def test_foreign_host_is_rejected(client: TestClient) -> None:
    assert client.get("/", headers={"Host": "evil.example"}).status_code == 400
    assert client.get("/", headers={"Host": "localhost:8000"}).status_code == 200


def question_ids(kind: str = "basic", slug: str = "python") -> list[int]:
    return [
        row[0]
        for row in sql(
            "SELECT q.id FROM quiz_questions q JOIN skills s ON s.id = q.skill_id "
            "WHERE s.slug = :slug AND q.kind = :kind ORDER BY q.position",
            slug=slug,
            kind=kind,
        )
    ]


def test_tree_pages(client: TestClient) -> None:
    page = client.get("/tree").text
    assert 'href="/tree/demo"' in page and 'data-node="python"' in page
    assert 'data-node="dir:demo"' in page
    # The direction hangs off the deepest core skill it targets only.
    assert 'data-edge="llm-basics>dir:demo"' in page
    assert 'data-edge="python>dir:demo"' not in page
    direction = client.get("/tree/demo").text
    assert 'data-edge="python>llm-apis"' in direction
    assert "Middle" in direction and "0%" in direction
    assert "Готовність за напрямами" in client.get("/").text
    for url in ("/tree/core", "/tree/nope", "/skill/nope", "/skill/python/quiz/nope"):
        assert client.get(url).status_code == 404


def test_quiz_grading(client: TestClient) -> None:
    ids = question_ids()
    # In the fixture the first option is always the right one.
    wrong = client.post("/api/skill/python/quiz/basic", json={"answers": {q: 1 for q in ids}})
    assert wrong.status_code == 200
    data = wrong.json()
    assert (data["correct"], data["total"], data["passed"], data["level"]) == (0, 5, False, 0)
    assert data["answers"][0]["right"] == 0 and data["answers"][0]["why"] == "Бо так."
    answers = {qid: 0 for qid in ids[:4]} | {ids[4]: 1}
    data = client.post("/api/skill/python/quiz/basic", json={"answers": answers}).json()
    assert (data["correct"], data["passed"], data["level"]) == (4, True, 1)
    assert sql("SELECT count(*) FROM quiz_attempts") == [(2,)]
    other = question_ids("advanced")[0]
    foreign = client.post(
        "/api/skill/python/quiz/basic", json={"answers": {q: 0 for q in ids} | {other: 0}}
    )
    assert foreign.status_code == 422 and "reload the page" in foreign.json()["detail"]
    assert client.post("/api/skill/nope/quiz/basic", json={"answers": {}}).status_code == 404
    page = client.get("/skill/python").text
    assert "4 / 5" in page


def test_incomplete_quiz_is_rejected_without_revealing_answers(client: TestClient) -> None:
    ids = question_ids()
    for answers in ({}, {ids[0]: 0}):
        response = client.post("/api/skill/python/quiz/basic", json={"answers": answers})
        assert response.status_code == 422
        assert "right" not in response.text
    assert sql("SELECT count(*) FROM quiz_attempts") == [(0,)]


def test_quiz_page_does_not_leak_the_answer(client: TestClient) -> None:
    page = client.get("/skill/python/quiz/basic").text
    assert "data-correct" not in page and '"correct"' not in page
    # Every option of a question appears once, by its stored index only.
    for block in page.split('data-question="')[1:]:
        options = re.findall(r'data-option="(\d+)"', block)
        assert sorted(options) == [str(i) for i in range(len(options))]
    # Options carry their stored index; the right one (index 0) is not always shown first.
    firsts = set()
    for _ in range(20):
        html = client.get("/skill/python/quiz/basic").text
        firsts.add(html.split('data-option="', 1)[1][0])
    assert len(firsts) > 1


def test_full_path_to_level_4(client: TestClient) -> None:
    slug = "python"
    client.post(f"/api/skill/{slug}/quiz/basic", json={"answers": {q: 0 for q in question_ids()}})
    tasks = [
        r[0]
        for r in sql(
            "SELECT t.id FROM skill_tasks t JOIN skills s ON s.id = t.skill_id "
            "WHERE s.slug = 'python'"
        )
    ]
    state = None
    for task_id in tasks:
        state = client.post("/api/skill-task", json={"id": task_id, "done": True}).json()
    assert state and state["level"] == 2 and state["tasks"] == [2, 2]

    bad = client.post(
        f"/api/skill/{slug}/project", json={"url": "javascript:alert(1)", "done": True}
    )
    assert bad.status_code == 422
    assert (
        client.post(f"/api/skill/{slug}/project", json={"url": "", "done": True}).status_code == 422
    )
    ok = client.post(
        f"/api/skill/{slug}/project", json={"url": "https://github.com/a/b", "done": True}
    )
    assert ok.json()["level"] == 3

    advanced = {q: 0 for q in question_ids("advanced")}
    assert (
        client.post(f"/api/skill/{slug}/quiz/advanced", json={"answers": advanced}).json()["level"]
        == 3
    )
    short = client.post(f"/api/skill/{slug}/explanation", json={"text": "too short"})
    assert short.json()["level"] == 3
    # Surrounding whitespace does not count towards the minimum.
    padded = "x" * 299 + " " * 20
    assert client.post(f"/api/skill/{slug}/explanation", json={"text": padded}).json()["level"] == 3
    exact = "x" * 300
    assert client.post(f"/api/skill/{slug}/explanation", json={"text": exact}).json()["level"] == 4
    blank = client.post(f"/api/skill/{slug}/explanation", json={"text": "   \n  "})
    assert blank.json()["level"] == 3
    assert sql("SELECT explanation FROM skills WHERE slug = 'python'") == [(None,)]
    long = client.post(f"/api/skill/{slug}/explanation", json={"text": "trade-off " * 40})
    assert long.json()["level"] == 4

    # demo targets python 2/3: with python at 4 the direction readiness rises.
    assert "met-senior" in client.get("/tree/demo").text
    # Undoing the project drops the level back to 2.
    undo = client.post(
        f"/api/skill/{slug}/project", json={"url": "https://github.com/a/b", "done": False}
    )
    assert undo.json()["level"] == 2
    assert client.post("/api/skill-task", json={"id": 999999, "done": True}).status_code == 404
