from pathlib import Path

import pytest

from tests.conftest import FIXTURE_PORTFOLIO, run_in_db, sql
from tracker import models as m
from tracker import portfolio_repository as pf
from tracker.cli import DEFAULT_PORTFOLIO, DEFAULT_SKILLS
from tracker.portfolio import SkillNeed, load_portfolio, parse_portfolio
from tracker.portfolio_repository import import_portfolio
from tracker.skills import SkillFileError, load_tree

FIXTURE = {p.name: p.read_text(encoding="utf-8") for p in FIXTURE_PORTFOLIO.glob("*.md")}


def files_with(name: str, old: str, new: str) -> dict[str, str]:
    assert old in FIXTURE[name], old
    return {**FIXTURE, name: FIXTURE[name].replace(old, new, 1)}


def parse_with(name: str, old: str, new: str, known: set[str] | None = None) -> None:
    parse_portfolio(files_with(name, old, new), known)


def test_fixture_portfolio_parses() -> None:
    portfolio = load_portfolio(FIXTURE_PORTFOLIO)
    assert [p.slug for p in portfolio.projects] == ["alpha", "beta"]
    alpha = portfolio.projects[0]
    assert alpha.title.en == "Alpha"
    assert alpha.skills == [SkillNeed("python", 2), SkillNeed("llm-apis", 1)]
    assert alpha.order == 1 and alpha.file == "alpha.md"
    assert alpha.description.uk == "Опис альфи."
    assert [r.en for r in alpha.requirements] == [
        "First alpha requirement.",
        "Second alpha requirement.",
    ]
    assert portfolio.projects[1].skills == []
    # A line without a language prefix is the same text in both languages.
    assert portfolio.common[1].uk == portfolio.common[1].en == "Docker Compose"
    assert [j.en for j in portfolio.job] == ["Update the CV."]


def test_projects_follow_order_not_file_name() -> None:
    files = files_with("alpha.md", "order: 1", "order: 3")
    assert [p.slug for p in parse_portfolio(files).projects] == ["beta", "alpha"]


def test_real_portfolio_parses_against_the_real_tree() -> None:
    tree = load_tree(DEFAULT_SKILLS)
    portfolio = load_portfolio(DEFAULT_PORTFOLIO, tree.skills)
    assert portfolio.projects and portfolio.common and portfolio.job


@pytest.mark.parametrize(
    ("name", "old", "new", "message"),
    [
        ("common.md", "## Job search", "## Jobs", "unknown section 'Jobs'"),
        ("common.md", "- uk: Оновити CV.\n  en: Update the CV.\n", "", "the list is empty"),
        ("common.md", "\n## Job search", "\n# Jobs", "exactly one `# ` heading"),
        ("common.md", "## Common requirements", "## Job search", "duplicate section"),
        ("alpha.md", "skills: python 2, llm-apis 1", "skills: python 2, python 1", "listed twice"),
        (
            "alpha.md",
            "skills: python 2, llm-apis 1",
            "skills: Python 2",
            "expected `<skill-slug> <level>`",
        ),
        ("alpha.md", "skills: python 2, llm-apis 1", "skills: python", "expected `<skill-slug>"),
        ("alpha.md", "skills: python 2, llm-apis 1", "skills: python 5", "level must be 1–4"),
        ("alpha.md", "skills: python 2, llm-apis 1", "skills: python 0", "level must be 1–4"),
        ("alpha.md", "order: 1\n", "", "missing `order: <number>`"),
        ("beta.md", "order: 2", "order: 1", "also used by alpha.md"),
        ("beta.md", "## Requirements\n\n- Single", "## Needs\n\n- Single", "unknown section"),
        ("beta.md", "- Single beta requirement.\n", "", "the list is empty"),
        ("beta.md", "uk: Бета\nen: Beta\n", "uk: Бета\nen: Beta\nowner: me\n", "owner"),
        ("beta.md", "## Description", "### Description", "skips a level"),
    ],
)
def test_parser_errors(name: str, old: str, new: str, message: str) -> None:
    with pytest.raises(SkillFileError) as error:
        parse_with(name, old, new)
    assert message in str(error.value)
    assert str(error.value).startswith(f"{name}:")


def test_missing_description_common_and_projects() -> None:
    files = files_with(
        "beta.md", "## Description\n\nuk: Опис бети.\nen: Description of beta.\n\n", ""
    )
    with pytest.raises(SkillFileError, match="has no `## Description`"):
        parse_portfolio(files)
    with pytest.raises(SkillFileError, match="no common.md"):
        parse_portfolio({k: v for k, v in FIXTURE.items() if k != "common.md"})
    with pytest.raises(SkillFileError, match="no project files"):
        parse_portfolio({"common.md": FIXTURE["common.md"]})
    with pytest.raises(SkillFileError, match="must be a slug"):
        parse_portfolio({**FIXTURE, "Bad_Name.md": FIXTURE["beta.md"]})


def test_unknown_skill_is_rejected_only_with_known_skills() -> None:
    parse_with("alpha.md", "llm-apis 1", "rag 1")
    with pytest.raises(SkillFileError, match="alpha.md: unknown skill 'rag'"):
        parse_with("alpha.md", "llm-apis 1", "rag 1", known={"python", "llm-apis"})


def test_missing_folder() -> None:
    with pytest.raises(SkillFileError, match="does not exist"):
        load_portfolio(Path("/nonexistent/portfolio"))


def reimport(files: dict[str, str]) -> list[str]:
    async def go(session):  # type: ignore[no-untyped-def]
        summary = await import_portfolio(session, parse_portfolio(files))
        return summary.warnings

    return run_in_db(go)


def test_reimport_keeps_progress(db: str) -> None:
    sql("UPDATE portfolio_items SET done = true, done_at = now()")
    sql(
        "UPDATE portfolio_projects SET repo_url = 'https://github.com/a/alpha' WHERE slug = 'alpha'"
    )
    alpha = FIXTURE["alpha.md"].replace("- uk: Друга вимога альфи.", "- uk: Нова вимога альфи.")
    edited = {**FIXTURE, "alpha.md": alpha.replace("Description of alpha.", "New description.")}
    assert reimport(edited) == []
    assert sql(
        "SELECT repo_url, description->>'en' FROM portfolio_projects WHERE slug = 'alpha'"
    ) == [("https://github.com/a/alpha", "New description.")]
    rows = sql(
        "SELECT i.text->>'uk', i.done FROM portfolio_items i JOIN portfolio_projects p "
        "ON p.id = i.project_id WHERE p.slug = 'alpha' AND i.kind = 'requirement' "
        "ORDER BY i.position"
    )
    # A changed text is a new item; the other one keeps its state.
    assert rows == [("Перша вимога альфи.", True), ("Нова вимога альфи.", False)]
    assert sql("SELECT done FROM portfolio_items WHERE kind = 'job'") == [(True,)]
    assert sql("SELECT count(*) FROM portfolio_items WHERE kind = 'common' AND done") == [(4,)]


def test_removing_a_project_with_progress_warns(db: str) -> None:
    sql("UPDATE portfolio_projects SET repo_url = 'https://github.com/a/beta' WHERE slug = 'beta'")
    without_beta = {k: v for k, v in FIXTURE.items() if k != "beta.md"}
    warnings = reimport(without_beta)
    assert warnings == ["portfolio project 'beta' was removed together with its progress"]
    assert sql("SELECT slug FROM portfolio_projects") == [("alpha",)]
    assert sql("SELECT count(*) FROM portfolio_items") == [(5,)]


def project_view(levels: dict[str, int], done: int = 0, repo: str | None = None) -> pf.ProjectView:
    needs = {"python": 2, "llm-apis": 1}
    project = m.PortfolioProject(slug="alpha", repo_url=repo)
    items = [m.PortfolioItem(done=i < done) for i in range(2)]
    gaps = [pf.SkillGap(slug, needed, levels.get(slug, 0)) for slug, needed in needs.items()]
    return pf.ProjectView(project, items, [], gaps)


@pytest.mark.parametrize(
    ("levels", "done", "repo", "status"),
    [
        ({}, 0, None, pf.BLOCKED),
        ({"python": 1, "llm-apis": 4}, 0, None, pf.BLOCKED),
        ({"python": 2, "llm-apis": 1}, 0, None, pf.UNLOCKED),
        ({"python": 3, "llm-apis": 2}, 0, None, pf.UNLOCKED),
        # Started work is in progress even while a skill is below its level.
        ({}, 1, None, pf.IN_PROGRESS),
        ({}, 0, "https://github.com/a/alpha", pf.IN_PROGRESS),
        ({}, 2, None, pf.IN_PROGRESS),
        ({}, 2, "https://github.com/a/alpha", pf.DONE),
    ],
)
def test_project_status(levels: dict[str, int], done: int, repo: str | None, status: str) -> None:
    assert project_view(levels, done, repo).status == status


def test_missing_skills() -> None:
    view = project_view({"python": 1, "llm-apis": 1})
    assert view.skills_met == 1
    assert [(g.slug, g.level, g.needed) for g in view.missing] == [("python", 1, 2)]


def test_reimport_stores_skill_levels(db: str) -> None:
    assert sql("SELECT skills FROM portfolio_projects WHERE slug = 'alpha'") == [
        ([{"slug": "python", "level": 2}, {"slug": "llm-apis", "level": 1}],)
    ]
