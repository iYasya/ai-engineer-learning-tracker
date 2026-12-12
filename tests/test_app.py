import re
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from tests.conftest import FIXTURE_SKILLS, run_in_db, sql
from tracker.skill_importer import import_skills
from tracker.skill_repository import load_tree
from tracker.skills import QUIZ_SIZE


@pytest.mark.parametrize("lang", ["uk", "en"])
@pytest.mark.parametrize(
    "url",
    [
        "/",
        "/portfolio",
        "/journal",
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
    response = client.get("/lang/en?next=/journal", follow_redirects=False)
    assert response.status_code == 303
    assert response.headers["location"] == "/journal"
    assert "lang=en" in response.headers["set-cookie"]
    response = client.get("/lang/en?next=//evil.example", follow_redirects=False)
    assert response.headers["location"] == "/"


@pytest.mark.parametrize("url", ["/plan", "/week/1", "/reference", "/time"])
def test_the_week_plan_is_gone(client: TestClient, url: str) -> None:
    assert client.get(url).status_code == 404
    tables = {row[0] for row in sql("SELECT tablename FROM pg_tables WHERE schemaname = 'public'")}
    assert not {"weeks", "stages", "tasks", "reviews", "settings", "time_entries"} & tables
    page = client.get("/").text
    assert 'href="/plan"' not in page and 'href="/portfolio"' in page and 'href="/journal"' in page


BIG = 2**40


@pytest.mark.parametrize(
    ("method", "url", "body"),
    [
        ("post", "/api/skill-task", {"id": BIG, "done": True}),
        ("post", "/api/portfolio-item", {"id": BIG, "done": True}),
        ("post", f"/api/journal/{BIG}", {"text": "x"}),
        ("delete", f"/api/journal/{BIG}", None),
    ],
)
def test_out_of_range_ids_are_422(client: TestClient, method: str, url: str, body: dict) -> None:
    if body is None:
        assert getattr(client, method)(url).status_code == 422
    else:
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
    # The overview holds every skill, not only the core trunk.
    assert 'data-node="llm-apis"' in page and 'data-edge="python>llm-apis"' in page
    assert "dir:" not in page
    # Nothing is done yet: roots can be learned, skills with prerequisites are locked.
    assert 'class="node lvl-0 available" data-node="python"' in page
    assert 'class="node lvl-0 locked" data-node="llm-apis"' in page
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


def test_quiz_asks_a_random_sample_of_the_pool(
    client: TestClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setitem(QUIZ_SIZE, "basic", 3)
    ids = question_ids()
    seen = set()
    for _ in range(20):
        page = client.get("/skill/python/quiz/basic").text
        shown = [int(q) for q in re.findall(r'data-question="(\d+)"', page)]
        assert len(shown) == 3 and set(shown) <= set(ids)
        assert len(re.findall(r"data-goto=", page)) == 3
        seen |= set(shown)
    assert seen == set(ids)
    # The attempt is graded on the questions it answered, out of the sample size.
    data = client.post(
        "/api/skill/python/quiz/basic", json={"answers": {q: 0 for q in ids[2:]}}
    ).json()
    assert (data["correct"], data["total"], data["passed"]) == (3, 3, True)
    assert [a["id"] for a in data["answers"]] == ids[2:]
    for answers in (ids[:2], ids[:4]):
        response = client.post(
            "/api/skill/python/quiz/basic", json={"answers": {q: 0 for q in answers}}
        )
        assert response.status_code == 422 and "right" not in response.text
    assert sql("SELECT count(*) FROM quiz_attempts") == [(1,)]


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
    optional = sql(
        "SELECT t.id FROM skill_tasks t JOIN skills s ON s.id = t.skill_id "
        "WHERE s.slug = 'python' AND t.text->>'en' LIKE '(Optional)%'"
    )
    assert len(tasks) == 3 and len(optional) == 1
    state = None
    for task_id in tasks:
        if task_id != optional[0][0]:
            state = client.post("/api/skill-task", json={"id": task_id, "done": True}).json()
    # The optional task stays unchecked and does not block level 2.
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


def item_ids(project: str | None, kind: str | None = None) -> list[int]:
    owner = (
        "i.project_id IS NULL"
        if project is None
        else "i.project_id = (SELECT id FROM portfolio_projects WHERE slug = :slug)"
    )
    kinds = " AND i.kind = :kind" if kind else ""
    return [
        row[0]
        for row in sql(
            f"SELECT i.id FROM portfolio_items i WHERE {owner}{kinds} ORDER BY i.kind, i.position",
            slug=project,
            kind=kind,
        )
    ]


def activity() -> list[tuple[str, dict]]:
    return [(r[0], r[1]) for r in sql("SELECT kind, data FROM activity ORDER BY id")]


def test_portfolio_page_and_checklist(client: TestClient) -> None:
    client.cookies.set("lang", "en")
    page = client.get("/portfolio").text
    assert 'id="alpha"' in page and 'id="beta"' in page and 'id="job-search"' in page
    # Common requirements are copied into every project.
    assert page.count("README with the architecture.") == 2
    assert 'data-progress="portfolio">0 / 8' in page
    alpha = item_ids("alpha")
    assert len(alpha) == 4 and len(item_ids("beta")) == 3 and len(item_ids(None)) == 1

    data = client.post("/api/portfolio-item", json={"id": alpha[0], "done": True}).json()
    assert data["progress"] == {
        "portfolio": [1, 8],
        "project-alpha": [1, 4],
        "project-beta": [0, 3],
        "job": [0, 1],
    }
    # Saving the same state twice logs it once.
    client.post("/api/portfolio-item", json={"id": alpha[0], "done": True})
    job = item_ids(None)[0]
    assert client.post("/api/portfolio-item", json={"id": job, "done": True}).json()["progress"][
        "job"
    ] == [1, 1]
    assert [k for k, _ in activity()] == ["portfolio_item", "portfolio_item"]
    assert client.post("/api/portfolio-item", json={"id": 999999, "done": True}).status_code == 404


def test_project_statuses_on_portfolio_and_dashboard(client: TestClient) -> None:
    client.cookies.set("lang", "en")
    page = client.get("/portfolio").text
    # alpha needs python 2 and llm-apis 1 and nothing is learned yet; beta needs no skill.
    assert 'class="badge project-status status-blocked" data-project-status="alpha"' in page
    assert 'class="badge project-status status-unlocked" data-project-status="beta"' in page
    assert page.count('class="chip chip-missing"') == 2
    dashboard = client.get("/").text
    assert 'data-unlocked="beta"' in dashboard and 'data-closest="alpha"' in dashboard
    assert 'data-started="alpha"' not in dashboard

    data = client.post("/api/portfolio-item", json={"id": item_ids("alpha")[0], "done": True})
    assert data.json()["statuses"] == {"alpha": "in_progress", "beta": "unlocked"}
    dashboard = client.get("/").text
    assert 'data-started="alpha"' in dashboard and 'data-closest="alpha"' not in dashboard


def beta_section(client: TestClient) -> str:
    return client.get("/portfolio").text.split('id="beta"', 1)[1].split("</section>", 1)[0]


def test_portfolio_project_completes_with_all_items_and_a_repo(client: TestClient) -> None:
    for item in item_ids("beta"):
        client.post("/api/portfolio-item", json={"id": item, "done": True})
    # Every item is done, but without a repository link the project is not complete.
    assert "status-done" not in beta_section(client)
    assert sql("SELECT count(*) FROM portfolio_projects WHERE repo_url IS NOT NULL") == [(0,)]
    bad = client.post("/api/portfolio/beta/repo", json={"url": "javascript:alert(1)"})
    assert bad.status_code == 422
    assert client.post("/api/portfolio/nope/repo", json={"url": ""}).status_code == 404
    ok = client.post("/api/portfolio/beta/repo", json={"url": " https://github.com/a/beta "})
    assert ok.status_code == 200
    assert sql("SELECT repo_url FROM portfolio_projects WHERE slug = 'beta'") == [
        ("https://github.com/a/beta",)
    ]
    assert "status-done" in beta_section(client)
    assert "1 / 2" in client.get("/").text  # projects done tile
    assert 'data-status-count="done">Завершено: 1' in client.get("/").text
    # Clearing the link un-completes the project.
    client.post("/api/portfolio/beta/repo", json={"url": ""})
    assert sql("SELECT repo_url FROM portfolio_projects WHERE slug = 'beta'") == [(None,)]
    assert activity()[-1] == ("portfolio_repo", {"url": ""})


def ladder_state(client: TestClient, slug: str = "python") -> list[tuple[str, str, bool]]:
    """(step, state, open) for each card of a skill's level ladder."""
    page = client.get(f"/skill/{slug}").text
    cards = re.findall(r'<li class="step (\w+)" data-step="(\w+)">\s*<details( open)?>', page)
    return [(step, state, bool(is_open)) for state, step, is_open in cards]


def test_skill_ladder_opens_only_the_next_step(client: TestClient) -> None:
    assert ladder_state(client) == [
        ("basic_quiz", "current", True),
        ("tasks", "locked", False),
        ("project", "locked", False),
        ("advanced", "locked", False),
    ]
    client.post("/api/skill/python/quiz/basic", json={"answers": {q: 0 for q in question_ids()}})
    assert ladder_state(client) == [
        ("basic_quiz", "done", False),
        ("tasks", "current", True),
        ("project", "locked", False),
        ("advanced", "locked", False),
    ]


def test_portfolio_highlights_only_complete_projects(client: TestClient) -> None:
    def state() -> str:
        page = client.get("/portfolio").text
        return re.search(r'class="panel project([^"]*)" id="beta"', page).group(1).strip()

    assert state() == ""
    client.post("/api/portfolio/beta/repo", json={"url": "https://github.com/a/beta"})
    assert state() == ""  # a repository alone is not enough
    for item in item_ids("beta"):
        client.post("/api/portfolio-item", json={"id": item, "done": True})
    assert state() == "complete"


def test_skill_progress_is_logged_with_level_changes(client: TestClient) -> None:
    ids = question_ids()
    client.post("/api/skill/python/quiz/basic", json={"answers": {q: 0 for q in ids}})
    task = sql(
        "SELECT t.id FROM skill_tasks t JOIN skills s ON s.id = t.skill_id "
        "WHERE s.slug = 'python' ORDER BY t.position LIMIT 1"
    )[0][0]
    client.post("/api/skill-task", json={"id": task, "done": True})
    client.post("/api/skill-task", json={"id": task, "done": False})
    log = activity()
    assert log[0] == ("quiz", {"kind": "basic", "correct": 5, "total": 5, "passed": True})
    assert log[1] == ("level", {"from": 0, "to": 1})
    assert [k for k, _ in log[2:]] == ["skill_task", "skill_task"]
    assert [d["done"] for _, d in log[2:]] == [True, False]

    client.cookies.set("lang", "en")
    journal = client.get("/journal").text
    assert "L0 → <strong>L1</strong>" in journal and "5 / 5" in journal
    # Today counts as active: a quiz, a level and a task done (the undo does not count).
    assert '<div class="tile-value">3 <small>' in journal


def _with_extra_direction(tmp_path: Path) -> None:
    """Add direction `extra` (after demo): python, llm-basics and its own extra-apis,
    which needs only python."""
    for path in FIXTURE_SKILLS.glob("*.md"):
        (tmp_path / path.name).write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
    extra = (FIXTURE_SKILLS / "demo.md").read_text(encoding="utf-8")
    extra = extra.replace("requires: python, llm-basics", "requires: python")
    extra = extra.replace("llm-apis", "extra-apis").replace("order: 1", "order: 2")
    (tmp_path / "extra.md").write_text(extra, encoding="utf-8")
    run_in_db(lambda session: import_skills(session, tmp_path))


def _dashboard(client: TestClient) -> tuple[str, list[str], list[str]]:
    page = client.get("/").text
    main = re.search(r'data-main="([^"]+)"', page)
    assert main
    return (
        main.group(1),
        re.findall(r'data-next-skill="([^"]+)"', page),
        re.findall(r'data-next-step="([^"]+)"', page),
    )


def test_dashboard_plans_around_the_main_direction(client: TestClient, tmp_path: Path) -> None:
    _with_extra_direction(tmp_path)
    # No choice yet: the best-ranked direction (a tie, so the first) is the main one.
    # python is a target of demo; extra-apis needs python at L2.
    assert _dashboard(client) == ("demo", [], ["python:basic_quiz"])
    page = client.get("/").text
    assert 'data-main-direction="extra"' in page and 'data-main-direction="demo"' not in page

    client.post("/api/skill/python/quiz/basic", json={"answers": {q: 0 for q in question_ids()}})
    assert _dashboard(client) == ("demo", [], ["python:tasks"])

    tasks = sql(
        "SELECT t.id FROM skill_tasks t JOIN skills s ON s.id = t.skill_id WHERE s.slug = 'python'"
    )
    for (task,) in tasks:
        client.post("/api/skill-task", json={"id": task, "done": True})
    # extra-apis is outside demo: a skill to take up. llm-apis still needs llm-basics.
    assert _dashboard(client) == (
        "demo",
        ["extra-apis"],
        ["python:project", "llm-basics:basic_quiz"],
    )

    # The skill stays on the list whatever its level: a failed quiz, then L1. demo is
    # pinned as main, or passing the quiz would make extra the best-ranked direction.
    assert client.post("/api/main-direction", json={"slug": "demo"}).status_code == 200
    extra = question_ids(slug="extra-apis")
    client.post("/api/skill/extra-apis/quiz/basic", json={"answers": {q: 1 for q in extra}})
    assert _dashboard(client)[1] == ["extra-apis"]
    client.post("/api/skill/extra-apis/quiz/basic", json={"answers": {q: 0 for q in extra}})
    assert _dashboard(client)[:2] == ("demo", ["extra-apis"])
    item = client.get("/").text.split('data-next-skill="extra-apis"')[1].split("</li>")[0]
    assert "→ L2" in item
    sql(
        "DELETE FROM quiz_attempts "
        "WHERE skill_id = (SELECT id FROM skills WHERE slug = 'extra-apis')"
    )

    assert client.post("/api/main-direction", json={"slug": "extra"}).status_code == 200
    assert sql(
        "SELECT d.slug FROM preferences p JOIN directions d ON d.id = p.main_direction_id"
    ) == [("extra",)]
    # llm-apis is outside extra but locked; every target of extra gets a step, in tree order.
    assert _dashboard(client) == (
        "extra",
        [],
        ["python:project", "llm-basics:basic_quiz", "extra-apis:basic_quiz"],
    )
    page = client.get("/").text
    assert 'data-main-direction="demo"' in page and 'data-main-direction="extra"' not in page

    # The core trunk and unknown slugs cannot be the main direction.
    for slug in ("core", "nope"):
        assert client.post("/api/main-direction", json={"slug": slug}).status_code == 404
    assert client.post("/api/main-direction", json={"slug": "demo"}).status_code == 200
    assert _dashboard(client)[0] == "demo"


def test_next_skills_are_capped(client: TestClient) -> None:
    tree = run_in_db(load_tree)
    assert tree.main is not None and tree.main.slug == "demo"
    tree.main_direction_id = None
    tree.directions = [d for d in tree.directions if d.is_core]
    # No direction at all: nothing is excluded, python is the one available skill.
    assert tree.main is None
    assert [(s.slug, step) for s, step in tree.next_skills()] == [("python", "basic_quiz")]
    assert [s.slug for s in tree.next_skills(0)] == []
    assert tree.next_steps() == []


def test_journal_notes(client: TestClient) -> None:
    body = {"text": "  Learned **RRF** today  ", "skills": ["python", "python", "llm-apis"]}
    created = client.post("/api/journal", json=body)
    assert created.status_code == 200
    note = created.json()["id"]
    assert sql("SELECT text, skills FROM journal_notes") == [
        ("Learned **RRF** today", ["python", "llm-apis"])
    ]
    page = client.get("/journal").text
    assert f'data-note="{note}"' in page and "<strong>RRF</strong>" in page
    assert 'href="/skill/llm-apis"' in page

    for bad in ({"text": "   "}, {"text": "x", "skills": ["nope"]}, {"text": "x" * 20_001}):
        assert client.post("/api/journal", json=bad).status_code == 422
    assert client.post(f"/api/journal/{note}", json={"text": "  "}).status_code == 422

    assert client.post(f"/api/journal/{note}", json={"text": "Edited"}).status_code == 200
    assert sql("SELECT text, skills FROM journal_notes") == [("Edited", [])]
    assert client.post("/api/journal/999999", json={"text": "x"}).status_code == 404

    assert client.delete(f"/api/journal/{note}").status_code == 200
    assert sql("SELECT count(*) FROM journal_notes") == [(0,)]
    assert client.delete(f"/api/journal/{note}").status_code == 404
    # Notes are not activity.
    assert activity() == []


def test_paid_hint_wraps_paid_api_notes_only() -> None:
    from tracker.app import md_inline, paid_hint

    html = paid_hint(md_inline("Run it (Paid API, < $0.1.) on a (Rented GPU, ~$1.)"), 'a "b" <c>')
    abbr = '<abbr class="paid-hint" title="a &#34;b&#34; &lt;c&gt;">Paid API</abbr>'
    assert f"({abbr}, &lt; $0.1.)" in html
    assert "<abbr" not in html.split("Rented")[1]
    uk = paid_hint(md_inline("(Платний API, кілька центів.)"), "x")
    assert '<abbr class="paid-hint" title="x">Платний API</abbr>' in uk
