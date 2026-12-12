from pathlib import Path

import pytest

from tests.conftest import FIXTURE_SKILLS
from tracker.cli import DEFAULT_SKILLS
from tracker.skills import SkillFileError, load_tree, parse_tree


def fixture_files() -> dict[str, str]:
    return {p.name: p.read_text(encoding="utf-8") for p in FIXTURE_SKILLS.glob("*.md")}


def parse_with(name: str, old: str, new: str) -> None:
    files = fixture_files()
    assert old in files[name], old
    files[name] = files[name].replace(old, new, 1)
    parse_tree(files)


def test_fixture_tree_parses() -> None:
    tree = load_tree(FIXTURE_SKILLS)
    assert [g.slug for g in tree.groups] == ["core", "demo"]
    assert tree.core and tree.core.is_core and not tree.core.targets
    demo = tree.directions[0]
    assert [(x.skill, x.middle, x.senior) for x in demo.targets][0] == ("python", 2, 3)
    skill = tree.skills["llm-apis"]
    assert skill.requires == ["python", "llm-basics"]
    assert skill.title.uk == "LLM API" and skill.title.en == "LLM APIs"
    assert skill.sources[0].url == "https://example.com/llm-apis"
    assert skill.tasks[0].en == "First task llm-apis."
    # A line without a language prefix is the same text in both languages.
    assert skill.tasks[1].uk == skill.tasks[1].en == "Second task llm-apis."
    question = skill.quizzes["basic"][0]
    assert len(question.options) == 3 and question.options[0].correct
    assert question.options[2].text.uk == "`None`"
    assert question.why and question.why.en == "Because."
    assert len(skill.quizzes["advanced"]) == 3


def test_real_skill_tree_is_valid() -> None:
    tree = load_tree(DEFAULT_SKILLS)
    assert tree.core is not None
    assert tree.directions


@pytest.mark.parametrize(
    ("name", "old", "new", "error"),
    [
        ("core.md", "en: Description of python.", "", "missing `en:`"),
        ("core.md", "- [ ] uk: Ні", "- [x] uk: Ні", "exactly one correct"),
        ("core.md", "- [ ] `None`\n", "", "3–5 options"),
        (
            "demo.md",
            "requires: python, llm-basics",
            "requires: python, nope",
            "unknown skill 'nope'",
        ),
        ("core.md", "en: Python\n", "en: Python\nrequires: llm-basics\n", "cycle"),
        ("demo.md", "| llm-basics | 1 | 2 |", "| llm-basics | 3 | 2 |", "Middle <= Senior"),
        ("demo.md", "| llm-basics | 1 | 2 |", "| ghost | 1 | 2 |", "unknown skill 'ghost'"),
        ("demo.md", "| llm-apis | 3 | 4 |\n", "", "not in this direction's targets"),
        (
            "demo.md",
            "- [Docs llm-apis](https://example.com/llm-apis)",
            "- Docs",
            "a source must be",
        ),
        ("demo.md", "### Project", "### Projects", "unknown skill subsection"),
        ("demo.md", "order: 1", "order: 0", "order 0 is used"),
        ("demo.md", "## Summary", "## Overview", "unknown section"),
        ("core.md", "\n#### 5\n", "\nstray line\n#### 5\n", "unexpected line"),
        ("core.md", "## Skill: python", "## Skill: Python", "invalid skill slug"),
        (
            "demo.md",
            "requires: python, llm-basics",
            "requires: python, llm-basics, python",
            "duplicate requirement python",
        ),
        (
            "demo.md",
            "requires: python, llm-basics",
            "requires: python, LLM basics",
            "invalid requirement slug",
        ),
        (
            "demo.md",
            "### Project",
            "### Tasks\n\n- Extra task.\n\n### Project",
            "duplicate section",
        ),
        ("demo.md", "## Skill: llm-apis", "## Targets\n\n## Skill: llm-apis", "duplicate section"),
        ("demo.md", "order: 1", "order: ²", "missing `order: <number>`"),
        ("demo.md", "| llm-basics | 1 | 2 |", "| llm-basics | 1 | ² |", "a target row is"),
        ("core.md", "en: Python\n", "en: Python <!-- todo -->\n", "must start its own line"),
        ("core.md", "en: Python\n", "en: Python\n<!-- note --> uk: x\n", "text after `-->`"),
        ("core.md", "order: 0\n", "order: 0\n\n## Summary\n\nuk: С.\nen: S.\n", "no summary"),
        (
            "core.md",
            "uk: (Опційно) Третя задача python.",
            "uk: Третя задача python.",
            "in both languages or neither",
        ),
        (
            "core.md",
            "- Second task python.\n",
            "- uk: (Опційно) Д.\n  en: (Optional) S.\n",
            "at least 2 required",
        ),
    ],
)
def test_invalid_content_is_reported(name: str, old: str, new: str, error: str) -> None:
    with pytest.raises(SkillFileError, match=error):
        parse_with(name, old, new)


def test_too_few_questions_is_reported() -> None:
    files = fixture_files()
    text = files["demo.md"]
    start = text.index("### Quiz: advanced")
    files["demo.md"] = text[: text.index("#### 3", start)]
    with pytest.raises(SkillFileError, match="at least 3 questions"):
        parse_tree(files)


def test_error_names_file_and_line(tmp_path: Path) -> None:
    for name, text in fixture_files().items():
        (tmp_path / name).write_text(text.replace("order: 1", "order: x"), encoding="utf-8")
    with pytest.raises(SkillFileError, match=r"^demo\.md:1: missing `order"):
        load_tree(tmp_path)


def test_comments_on_their_own_lines_are_ignored() -> None:
    parse_with("core.md", "en: Python\n", "en: Python\n<!-- one line -->\n<!--\nblock\n-->\n")
