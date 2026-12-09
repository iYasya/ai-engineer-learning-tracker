"""Reads portfolio.md: the portfolio projects, the requirements every project shares
and the job search checklist. Same strict, line based format as skills/*.md:
anything the parser does not understand is an error with a file and line number.

```markdown
# Portfolio

## Common requirements

- uk: ...
  en: ...

## Job search

- uk: ...
  en: ...

## Project: enterprise-knowledge-assistant

uk: Enterprise Knowledge Assistant
en: Enterprise Knowledge Assistant
skills: rag-pipelines, retrieval-quality

### Description

uk: ...
en: ...

### Requirements

- uk: ...
  en: ...
```
"""

from __future__ import annotations

from collections.abc import Collection
from dataclasses import dataclass
from pathlib import Path

from tracker.skills import SLUG_RE, SkillFileError, Text, _children, _Node, _Reader

COMMON = "Common requirements"
JOB = "Job search"
PROJECT_PREFIX = "Project: "


@dataclass
class Project:
    slug: str
    title: Text
    skills: list[str]
    description: Text
    requirements: list[Text]
    line: int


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


def _parse_project(reader: _Reader, node: _Node, slug: str) -> Project:
    values = reader.fields(node.body, allowed=("uk", "en", "skills"))
    title = reader.text(values, node.line, f"project {slug!r} title")
    skills: list[str] = []
    if "skills" in values:
        skills = [s.strip() for s in values["skills"][1].split(",") if s.strip()]
        for skill in skills:
            if not SLUG_RE.match(skill):
                raise reader.error(values["skills"][0], f"invalid skill slug {skill!r}")
        if len(set(skills)) != len(skills):
            raise reader.error(values["skills"][0], "a skill is listed twice")
    parts = _children(reader, node)
    for child in node.children:
        if child.title not in ("Description", "Requirements"):
            raise reader.error(child.line, f"unknown project subsection {child.title!r}")
        if child.children:
            raise reader.error(child.children[0].line, f"`### {child.title}` has no subsections")
    for name in ("Description", "Requirements"):
        if name not in parts:
            raise reader.error(node.line, f"project {slug!r} has no `### {name}`")
    description = parts["Description"]
    return Project(
        slug=slug,
        title=title,
        skills=skills,
        description=reader.text(
            reader.fields(description.body, ("uk", "en")), description.line, "description"
        ),
        requirements=_checklist(
            reader, parts["Requirements"].body, parts["Requirements"].line, "requirement"
        ),
        line=node.line,
    )


def parse_portfolio(text: str, file: str, known_skills: Collection[str] | None = None) -> Portfolio:
    """known_skills, when given, are the skill slugs a project may list."""
    reader = _Reader(file)
    root = reader.outline(text)
    if len(root.children) != 1 or root.children[0].title != "Portfolio":
        raise reader.error(1, "the file has exactly one heading `# Portfolio`")
    top = root.children[0]
    if top.body:
        raise reader.error(top.body[0][0], f"unexpected line {top.body[0][1].strip()!r}")
    _children(reader, top)  # rejects repeated sections
    common: list[Text] = []
    job: list[Text] = []
    projects: list[Project] = []
    for child in top.children:
        if child.title in (COMMON, JOB):
            if child.children:
                raise reader.error(child.children[0].line, f"`## {child.title}` has no subsections")
            items = _checklist(reader, child.body, child.line, child.title.lower())
            if child.title == COMMON:
                common = items
            else:
                job = items
        elif child.title.startswith(PROJECT_PREFIX):
            slug = child.title.removeprefix(PROJECT_PREFIX).strip()
            if not SLUG_RE.match(slug):
                raise reader.error(child.line, f"invalid project slug {slug!r}")
            project = _parse_project(reader, child, slug)
            if known_skills is not None:
                for skill in project.skills:
                    if skill not in known_skills:
                        raise reader.error(child.line, f"unknown skill {skill!r}")
            projects.append(project)
        else:
            raise reader.error(child.line, f"unknown section {child.title!r}")
    if not projects:
        raise reader.error(top.line, "no `## Project: <slug>` section")
    return Portfolio(common, job, projects)


def load_portfolio(path: Path, known_skills: Collection[str] | None = None) -> Portfolio:
    if not path.is_file():
        raise SkillFileError(f"{path} does not exist")
    return parse_portfolio(path.read_text(encoding="utf-8"), path.name, known_skills)
