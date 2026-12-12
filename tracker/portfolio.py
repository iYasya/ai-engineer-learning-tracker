"""Reads the portfolio/ folder: the portfolio projects, the requirements every project
shares and the job search checklist. Same strict, line based format as skills/*.md:
anything the parser does not understand is an error with a file and line number.
See portfolio/README.md for the format.
"""

from __future__ import annotations

from collections.abc import Collection
from dataclasses import dataclass
from pathlib import Path

from tracker.skills import (
    MAX_LEVEL,
    SLUG_RE,
    SkillFileError,
    Text,
    _children,
    _is_number,
    _Node,
    _Reader,
)

COMMON_FILE = "common.md"
COMMON = "Common requirements"
JOB = "Job search"


@dataclass
class SkillNeed:
    """A skill the project uses and the level it needs before the project is unlocked."""

    slug: str
    level: int


@dataclass
class Project:
    slug: str
    title: Text
    order: int
    skills: list[SkillNeed]
    description: Text
    requirements: list[Text]
    file: str


@dataclass
class Portfolio:
    common: list[Text]
    job: list[Text]
    projects: list[Project]


def _checklist(reader: _Reader, lines: list[tuple[int, str]], line: int, what: str) -> list[Text]:
    items = [reader.neutral_or_pair(item, what) for item in reader.items(lines)]
    if not items:
        raise reader.error(line, f"{what}: the list is empty")
    return items


def _single_heading(reader: _Reader, text: str, what: str) -> _Node:
    root = reader.outline(text)
    if len(root.children) != 1:
        line = root.children[1].line if len(root.children) > 1 else 1
        raise reader.error(line, f"{what} has exactly one `# ` heading")
    return root.children[0]


def parse_common(text: str, file: str = COMMON_FILE) -> tuple[list[Text], list[Text]]:
    """The common requirements and the job search checklist."""
    reader = _Reader(file)
    top = _single_heading(reader, text, file)
    if top.body:
        raise reader.error(top.body[0][0], f"unexpected line {top.body[0][1].strip()!r}")
    parts = _children(reader, top)  # rejects repeated sections
    for child in top.children:
        if child.title not in (COMMON, JOB):
            raise reader.error(child.line, f"unknown section {child.title!r}")
        if child.children:
            raise reader.error(child.children[0].line, f"`## {child.title}` has no subsections")
    lists = []
    for name in (COMMON, JOB):
        if name not in parts:
            raise reader.error(top.line, f"no `## {name}`")
        lists.append(_checklist(reader, parts[name].body, parts[name].line, name.lower()))
    return lists[0], lists[1]


def parse_project(text: str, file: str, slug: str) -> Project:
    reader = _Reader(file)
    top = _single_heading(reader, text, "a project file")
    values = reader.fields(top.body, allowed=("uk", "en", "order", "skills"))
    title = reader.text(values, top.line, "title")
    if "order" not in values or not _is_number(values["order"][1]):
        raise reader.error(top.line, "missing `order: <number>`")
    skills: list[SkillNeed] = []
    if "skills" in values:
        line, value = values["skills"]
        for entry in (e.strip() for e in value.split(",")):
            slug_part, _, level = entry.rpartition(" ")
            if not SLUG_RE.match(slug_part):
                raise reader.error(line, f"expected `<skill-slug> <level>`, got {entry!r}")
            if not _is_number(level) or not 1 <= int(level) <= MAX_LEVEL:
                raise reader.error(line, f"{slug_part}: the level must be 1–{MAX_LEVEL}")
            skills.append(SkillNeed(slug_part, int(level)))
        if len({s.slug for s in skills}) != len(skills):
            raise reader.error(line, "a skill is listed twice")
    parts = _children(reader, top)
    for child in top.children:
        if child.title not in ("Description", "Requirements"):
            raise reader.error(child.line, f"unknown section {child.title!r}")
        if child.children:
            raise reader.error(child.children[0].line, f"`## {child.title}` has no subsections")
    for name in ("Description", "Requirements"):
        if name not in parts:
            raise reader.error(top.line, f"project {slug!r} has no `## {name}`")
    description = parts["Description"]
    return Project(
        slug=slug,
        title=title,
        order=int(values["order"][1]),
        skills=skills,
        description=reader.text(
            reader.fields(description.body, ("uk", "en")), description.line, "description"
        ),
        requirements=_checklist(
            reader, parts["Requirements"].body, parts["Requirements"].line, "requirement"
        ),
        file=file,
    )


def parse_portfolio(
    files: dict[str, str], known_skills: Collection[str] | None = None
) -> Portfolio:
    """files maps a file name (`common.md` or `<project-slug>.md`) to its text.
    known_skills, when given, are the skill slugs a project may list."""
    if COMMON_FILE not in files:
        raise SkillFileError(f"no {COMMON_FILE}")
    common, job = parse_common(files[COMMON_FILE])
    projects: list[Project] = []
    for name, text in sorted(files.items()):
        if name == COMMON_FILE:
            continue
        slug = Path(name).stem
        if not SLUG_RE.match(slug):
            raise SkillFileError(f"{name}: the file name must be a slug like `my-project.md`")
        project = parse_project(text, name, slug)
        if known_skills is not None:
            for need in project.skills:
                if need.slug not in known_skills:
                    raise SkillFileError(f"{name}: unknown skill {need.slug!r}")
        projects.append(project)
    if not projects:
        raise SkillFileError("no project files")
    orders: dict[int, str] = {}
    for project in projects:
        if project.order in orders:
            raise SkillFileError(
                f"{project.file}: `order: {project.order}` is also used by {orders[project.order]}"
            )
        orders[project.order] = project.file
    projects.sort(key=lambda p: p.order)
    return Portfolio(common, job, projects)


def load_portfolio(directory: Path, known_skills: Collection[str] | None = None) -> Portfolio:
    if not directory.is_dir():
        raise SkillFileError(f"{directory} does not exist")
    files = {
        path.name: path.read_text(encoding="utf-8")
        for path in directory.glob("*.md")
        if path.name != "README.md"
    }
    return parse_portfolio(files, known_skills)
