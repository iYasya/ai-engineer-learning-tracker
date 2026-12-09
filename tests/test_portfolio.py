from pathlib import Path

import pytest

from tests.conftest import FIXTURE_PORTFOLIO, run_in_db, sql
from tracker.cli import DEFAULT_PORTFOLIO, DEFAULT_SKILLS
from tracker.portfolio import load_portfolio, parse_portfolio
from tracker.portfolio_repository import import_portfolio
from tracker.skills import SkillFileError, load_tree

FIXTURE = FIXTURE_PORTFOLIO.read_text(encoding="utf-8")


def parse_with(old: str, new: str, known: set[str] | None = None) -> None:
    assert old in FIXTURE, old
    parse_portfolio(FIXTURE.replace(old, new, 1), "portfolio.md", known)


def test_fixture_portfolio_parses() -> None:
    portfolio = load_portfolio(FIXTURE_PORTFOLIO)
    assert [p.slug for p in portfolio.projects] == ["alpha", "beta"]
    alpha = portfolio.projects[0]
    assert alpha.title.en == "Alpha" and alpha.skills == ["python", "llm-apis"]
    assert alpha.description.uk == "Опис альфи."
    assert [r.en for r in alpha.requirements] == [
        "First alpha requirement.",
        "Second alpha requirement.",
    ]
    assert portfolio.projects[1].skills == []
    # A line without a language prefix is the same text in both languages.
    assert portfolio.common[1].uk == portfolio.common[1].en == "Docker Compose"
    assert [j.en for j in portfolio.job] == ["Update the CV."]


def test_real_portfolio_parses_against_the_real_tree() -> None:
    tree = load_tree(DEFAULT_SKILLS)
    portfolio = load_portfolio(DEFAULT_PORTFOLIO, tree.skills)
    assert portfolio.projects and portfolio.common and portfolio.job


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        ("# Portfolio", "# Projects", "exactly one heading `# Portfolio`"),
        ("## Job search", "## Jobs", "unknown section 'Jobs'"),
        ("## Project: beta", "## Project: Beta!", "invalid project slug"),
        ("skills: python, llm-apis", "skills: python, python", "listed twice"),
        ("skills: python, llm-apis", "skills: Python", "invalid skill slug"),
        ("### Requirements\n\n- Single", "### Needs\n\n- Single", "unknown project subsection"),
        ("- Single beta requirement.\n", "", "the list is empty"),
        ("- uk: Оновити CV.\n  en: Update the CV.\n", "", "the list is empty"),
        ("uk: Бета\nen: Beta\n", "uk: Бета\nen: Beta\nowner: me\n", "owner"),
        ("## Project: alpha", "## Common requirements", "Common requirements"),
    ],
)
def test_parser_errors(old: str, new: str, message: str) -> None:
    with pytest.raises(SkillFileError, match="portfolio.md:") as error:
        parse_with(old, new)
    assert message in str(error.value)


def test_missing_description_and_no_projects() -> None:
    no_description = FIXTURE.replace(
        "### Description\n\nuk: Опис бети.\nen: Description of beta.\n\n", ""
    )
    with pytest.raises(SkillFileError, match="has no `### Description`"):
        parse_portfolio(no_description, "portfolio.md")
    head = FIXTURE.split("## Project: alpha")[0]
    with pytest.raises(SkillFileError, match="no `## Project: <slug>` section"):
        parse_portfolio(head, "portfolio.md")


def test_unknown_skill_is_rejected_only_with_known_skills() -> None:
    parse_with("llm-apis", "rag")
    with pytest.raises(SkillFileError, match="unknown skill 'rag'"):
        parse_with("llm-apis", "rag", known={"python", "llm-apis"})


def test_missing_file() -> None:
    with pytest.raises(SkillFileError, match="does not exist"):
        load_portfolio(Path("/nonexistent/portfolio.md"))


def reimport(text: str) -> list[str]:
    async def go(session):  # type: ignore[no-untyped-def]
        summary = await import_portfolio(session, parse_portfolio(text, "portfolio.md"))
        return summary.warnings

    return run_in_db(go)


def test_reimport_keeps_progress(db: str) -> None:
    sql("UPDATE portfolio_items SET done = true, done_at = now()")
    sql(
        "UPDATE portfolio_projects SET repo_url = 'https://github.com/a/alpha' WHERE slug = 'alpha'"
    )
    edited = FIXTURE.replace("- uk: Друга вимога альфи.", "- uk: Нова вимога альфи.").replace(
        "Description of alpha.", "New description."
    )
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
    without_beta = FIXTURE.split("## Project: beta")[0]
    warnings = reimport(without_beta)
    assert warnings == ["portfolio project 'beta' was removed together with its progress"]
    assert sql("SELECT slug FROM portfolio_projects") == [("alpha",)]
    assert sql("SELECT count(*) FROM portfolio_items") == [(5,)]
