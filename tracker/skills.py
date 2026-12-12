"""Reads the skill tree Markdown files (skills/*.md) into a domain model.

One file is one group of skills: `core.md` holds the trunk shared by every
direction, every other file is a direction (its file name is its slug). The
format is strict and line based; anything the parser does not understand is
an error with a file and line number, so content mistakes never pass silently.
See skills/README.md for the format.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

CORE_SLUG = "core"
MAX_LEVEL = 4
QUIZ_BASIC = "basic"
QUIZ_ADVANCED = "advanced"
QUIZ_KINDS = (QUIZ_BASIC, QUIZ_ADVANCED)
MIN_QUESTIONS = {QUIZ_BASIC: 5, QUIZ_ADVANCED: 3}
MAX_QUESTIONS = 50  # per quiz; the quiz API accepts at most this many answers
# Questions drawn at random from the pool for one attempt; at most 10, so keys 1-9 and 0 reach them.
QUIZ_SIZE = {QUIZ_BASIC: 8, QUIZ_ADVANCED: 5}
MIN_TASKS = 2  # required tasks, not counting optional ones
MIN_OPTIONS, MAX_OPTIONS = 3, 5

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
HEADING_RE = re.compile(r"^(#{1,4}) (.+?)\s*$")
FIELD_RE = re.compile(r"^([a-z]+(?:\.[a-z]+)?):(?: (.*))?$")
LINK_RE = re.compile(r"^\[([^\]]+)\]\((https?://[^\s)]+)\)$")
OPTION_RE = re.compile(r"^\[( |x)\] (.+)$")
ROW_RE = re.compile(r"^\|(.+)\|$")
DIGITS_RE = re.compile(r"[0-9]+")
SEPARATOR_RE = re.compile(r"^\|(?:\s*:?-+:?\s*\|)+$")


class SkillFileError(ValueError):
    """Invalid skill tree content."""


@dataclass(frozen=True)
class Text:
    """A value in both interface languages."""

    uk: str
    en: str

    def as_dict(self) -> dict[str, str]:
        return {"uk": self.uk, "en": self.en}


# A task whose text starts with this marker does not count toward the tasks step.
OPTIONAL_MARKER = Text("(Опційно)", "(Optional)")


def is_optional(task: Text) -> bool:
    return task.en.startswith(OPTIONAL_MARKER.en)


@dataclass
class Source:
    title: str
    url: str


@dataclass
class Option:
    text: Text
    correct: bool


@dataclass
class Question:
    text: Text
    options: list[Option]
    why: Text | None
    line: int


@dataclass
class Skill:
    slug: str
    title: Text
    requires: list[str]
    description: Text
    sources: list[Source]
    tasks: list[Text]
    project: Text
    quizzes: dict[str, list[Question]]
    file: str
    line: int


@dataclass
class Target:
    skill: str
    middle: int
    senior: int
    line: int


@dataclass
class Group:
    slug: str
    title: Text
    order: int
    summary: Text | None
    targets: list[Target]
    skills: list[Skill]
    file: str

    @property
    def is_core(self) -> bool:
        return self.slug == CORE_SLUG


@dataclass
class SkillTree:
    groups: list[Group]
    skills: dict[str, Skill] = field(default_factory=dict)

    @property
    def core(self) -> Group | None:
        return next((g for g in self.groups if g.is_core), None)

    @property
    def directions(self) -> list[Group]:
        return [g for g in self.groups if not g.is_core]


# --- low level ----------------------------------------------------------------


@dataclass
class _Node:
    level: int
    title: str
    line: int  # 1-based
    body: list[tuple[int, str]] = field(default_factory=list)
    children: list[_Node] = field(default_factory=list)


class _Reader:
    def __init__(self, file: str) -> None:
        self.file = file

    def error(self, line: int, message: str) -> SkillFileError:
        return SkillFileError(f"{self.file}:{line}: {message}")

    # Structure.

    def outline(self, text: str) -> _Node:
        root = _Node(0, "", 0)
        stack = [root]
        in_comment = False
        for number, raw in enumerate(text.split("\n"), start=1):
            line = raw.rstrip()
            if in_comment or line.lstrip().startswith("<!--"):
                end = line.find("-->")
                if end != -1 and line[end + 3 :].strip():
                    raise self.error(number, "text after `-->`: put a comment on its own lines")
                in_comment = end == -1
                continue
            if "<!--" in line:
                raise self.error(number, "a comment `<!--` must start its own line")
            if m := HEADING_RE.match(line):
                level = len(m.group(1))
                while stack[-1].level >= level:
                    stack.pop()
                if level != stack[-1].level + 1:
                    raise self.error(number, f"heading level {level} skips a level")
                node = _Node(level, m.group(2), number)
                stack[-1].children.append(node)
                stack.append(node)
            elif line.strip():
                if stack[-1] is root:
                    raise self.error(number, "text before the first heading")
                stack[-1].body.append((number, line))
        return root

    # Values.

    def neutral_or_pair(self, lines: list[tuple[int, str]], what: str) -> Text:
        """Either one language-neutral line or a `uk:` line followed by an `en:` line."""
        first_line, first = lines[0]
        first = first.strip()
        m = FIELD_RE.match(first)
        if m and m.group(1) in ("uk", "en"):
            if len(lines) != 2:
                raise self.error(first_line, f"{what}: expected a `uk:` and an `en:` line")
            pair = self.fields(lines, allowed=("uk", "en"))
            return self.text(pair, first_line, what)
        if len(lines) != 1:
            raise self.error(lines[1][0], f"{what}: unexpected line {lines[1][1].strip()!r}")
        return Text(first, first)

    def fields(
        self, lines: list[tuple[int, str]], allowed: tuple[str, ...]
    ) -> dict[str, tuple[int, str]]:
        result: dict[str, tuple[int, str]] = {}
        for number, line in lines:
            m = FIELD_RE.match(line.strip())
            if not m or m.group(1) not in allowed:
                raise self.error(number, f"unexpected line {line.strip()!r}")
            key, value = m.group(1), (m.group(2) or "").strip()
            if key in result:
                raise self.error(number, f"duplicate `{key}:`")
            if not value:
                raise self.error(number, f"`{key}:` is empty")
            result[key] = (number, value)
        return result

    def text(
        self, values: dict[str, tuple[int, str]], line: int, what: str, prefix: str = ""
    ) -> Text:
        uk, en = values.get(prefix + "uk"), values.get(prefix + "en")
        if uk is None or en is None:
            missing = prefix + ("uk" if uk is None else "en")
            raise self.error(line, f"{what}: missing `{missing}:`")
        return Text(uk[1], en[1])

    def items(self, lines: list[tuple[int, str]]) -> list[list[tuple[int, str]]]:
        """Split `- ` list items; indented lines continue the current item."""
        items: list[list[tuple[int, str]]] = []
        for number, line in lines:
            if line.startswith("- "):
                items.append([(number, line[2:])])
            elif line.startswith(" ") and items:
                items[-1].append((number, line.strip()))
            else:
                raise self.error(number, f"expected a `- ` list item, got {line.strip()!r}")
        return items


# --- sections -----------------------------------------------------------------


def _children(reader: _Reader, node: _Node) -> dict[str, _Node]:
    parts: dict[str, _Node] = {}
    for child in node.children:
        if child.title in parts:
            raise reader.error(child.line, f"duplicate section {child.title!r}")
        parts[child.title] = child
    return parts


def _is_number(value: str) -> bool:
    return DIGITS_RE.fullmatch(value) is not None


def _parse_question(reader: _Reader, node: _Node) -> Question:
    field_lines = [(n, line) for n, line in node.body if not line.startswith(("-", " "))]
    option_lines = [(n, line) for n, line in node.body if line.startswith(("-", " "))]
    values = reader.fields(field_lines, allowed=("uk", "en", "why.uk", "why.en"))
    text = reader.text(values, node.line, "question")
    why = None
    if "why.uk" in values or "why.en" in values:
        why = reader.text(values, node.line, "question explanation", prefix="why.")
    options = []
    for item in reader.items(option_lines):
        number, first = item[0]
        m = OPTION_RE.match(first)
        if not m:
            raise reader.error(number, "an option must start with `- [ ] ` or `- [x] `")
        option_text = reader.neutral_or_pair([(number, m.group(2)), *item[1:]], "option")
        options.append(Option(option_text, m.group(1) == "x"))
    if not MIN_OPTIONS <= len(options) <= MAX_OPTIONS:
        raise reader.error(
            node.line, f"a question needs {MIN_OPTIONS}–{MAX_OPTIONS} options, has {len(options)}"
        )
    if sum(o.correct for o in options) != 1:
        raise reader.error(node.line, "a question needs exactly one correct option `[x]`")
    if node.children:
        raise reader.error(node.children[0].line, "a question has no subsections")
    return Question(text, options, why, node.line)


def _parse_skill(reader: _Reader, node: _Node, slug: str) -> Skill:
    values = reader.fields(node.body, allowed=("uk", "en", "requires"))
    title = reader.text(values, node.line, f"skill {slug!r} title")
    requires = []
    if "requires" in values:
        requires_line = values["requires"][0]
        requires = [s.strip() for s in values["requires"][1].split(",") if s.strip()]
        for required in requires:
            if not SLUG_RE.match(required):
                raise reader.error(requires_line, f"invalid requirement slug {required!r}")
        if len(set(requires)) != len(requires):
            duplicates = sorted({r for r in requires if requires.count(r) > 1})
            raise reader.error(requires_line, f"duplicate requirement {', '.join(duplicates)}")
    parts = _children(reader, node)
    known = {"Description", "Sources", "Tasks", "Project", "Quiz: basic", "Quiz: advanced"}
    for child in node.children:
        if child.title not in known:
            raise reader.error(child.line, f"unknown skill subsection {child.title!r}")
    for name in known:
        if name not in parts:
            raise reader.error(node.line, f"skill {slug!r} has no `### {name}`")

    def plain(name: str) -> Text:
        part = parts[name]
        return reader.text(reader.fields(part.body, ("uk", "en")), part.line, name.lower())

    sources = []
    for item in reader.items(parts["Sources"].body):
        number, first = item[0]
        m = LINK_RE.match(" ".join(text for _, text in item))
        if not m:
            raise reader.error(number, "a source must be `- [Title](https://...)`")
        sources.append(Source(m.group(1), m.group(2)))
    tasks = [reader.neutral_or_pair(item, "task") for item in reader.items(parts["Tasks"].body)]

    quizzes: dict[str, list[Question]] = {}
    for kind in QUIZ_KINDS:
        part = parts[f"Quiz: {kind}"]
        if part.body:
            raise reader.error(part.body[0][0], "quiz questions go under `#### ` headings")
        quizzes[kind] = [_parse_question(reader, q) for q in part.children]

    return Skill(
        slug=slug,
        title=title,
        requires=requires,
        description=plain("Description"),
        sources=sources,
        tasks=tasks,
        project=plain("Project"),
        quizzes=quizzes,
        file=reader.file,
        line=node.line,
    )


def _parse_targets(reader: _Reader, node: _Node) -> list[Target]:
    rows = [(n, line.strip()) for n, line in node.body]
    if len(rows) < 2 or not ROW_RE.match(rows[0][1]) or not SEPARATOR_RE.match(rows[1][1]):
        raise reader.error(node.line, "targets must be a `| Skill | Middle | Senior |` table")
    header = [c.strip() for c in rows[0][1].strip("|").split("|")]
    if header != ["Skill", "Middle", "Senior"]:
        raise reader.error(rows[0][0], "the targets header must be `| Skill | Middle | Senior |`")
    targets = []
    for number, line in rows[2:]:
        if not ROW_RE.match(line):
            raise reader.error(number, f"expected a table row, got {line!r}")
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) != 3 or not _is_number(cells[1]) or not _is_number(cells[2]):
            raise reader.error(number, "a target row is `| skill-slug | 0-4 | 1-4 |`")
        middle, senior = int(cells[1]), int(cells[2])
        if not (0 <= middle <= senior <= MAX_LEVEL and senior >= 1):
            raise reader.error(number, "targets need 0 <= Middle <= Senior <= 4 and Senior >= 1")
        targets.append(Target(cells[0], middle, senior, number))
    return targets


def parse_group(text: str, file: str, slug: str) -> Group:
    reader = _Reader(file)
    root = reader.outline(text)
    if len(root.children) != 1:
        line = root.children[1].line if len(root.children) > 1 else 1
        raise reader.error(line, "a skill file has exactly one `# ` heading")
    top = root.children[0]
    values = reader.fields(top.body, allowed=("uk", "en", "order"))
    title = reader.text(values, top.line, "title")
    if "order" not in values or not _is_number(values["order"][1]):
        raise reader.error(top.line, "missing `order: <number>`")

    summary: Text | None = None
    targets: list[Target] = []
    skills: list[Skill] = []
    _children(reader, top)  # rejects a repeated `## Summary`, `## Targets` or skill
    for child in top.children:
        if child.title == "Summary":
            summary = reader.text(reader.fields(child.body, ("uk", "en")), child.line, "summary")
        elif child.title == "Targets":
            targets = _parse_targets(reader, child)
        elif child.title.startswith("Skill: "):
            skill_slug = child.title.removeprefix("Skill: ").strip()
            if not SLUG_RE.match(skill_slug):
                raise reader.error(child.line, f"invalid skill slug {skill_slug!r}")
            skills.append(_parse_skill(reader, child, skill_slug))
        else:
            raise reader.error(child.line, f"unknown section {child.title!r}")
        if child.title in ("Summary", "Targets") and child.children:
            raise reader.error(child.children[0].line, f"`## {child.title}` has no subsections")

    group = Group(
        slug=slug,
        title=title,
        order=int(values["order"][1]),
        summary=summary,
        targets=targets,
        skills=skills,
        file=file,
    )
    if group.is_core and (targets or summary is not None):
        raise reader.error(top.line, "core.md has no summary and no targets")
    if not group.is_core and (summary is None or not targets):
        raise reader.error(top.line, "a direction needs `## Summary` and `## Targets`")
    return group


# --- whole tree ---------------------------------------------------------------


def _check_tree(tree: SkillTree) -> None:
    for group in tree.groups:
        for skill in group.skills:
            if skill.slug in tree.skills:
                other = tree.skills[skill.slug]
                raise SkillFileError(
                    f"{skill.file}:{skill.line}: skill {skill.slug!r} is already defined in "
                    f"{other.file}:{other.line}"
                )
            tree.skills[skill.slug] = skill
    for skill in tree.skills.values():
        where = f"{skill.file}:{skill.line}"
        for required in skill.requires:
            if required not in tree.skills:
                raise SkillFileError(f"{where}: requires unknown skill {required!r}")
            if required == skill.slug:
                raise SkillFileError(f"{where}: a skill cannot require itself")
        for task in skill.tasks:
            if task.uk.startswith(OPTIONAL_MARKER.uk) != is_optional(task):
                raise SkillFileError(
                    f"{where}: task {task.en[:40]!r} must start with {OPTIONAL_MARKER.uk!r} "
                    f"and {OPTIONAL_MARKER.en!r} in both languages or neither"
                )
        if sum(not is_optional(task) for task in skill.tasks) < MIN_TASKS:
            raise SkillFileError(f"{where}: needs at least {MIN_TASKS} required tasks")
        if not skill.sources:
            raise SkillFileError(f"{where}: needs at least one source")
        for kind, minimum in MIN_QUESTIONS.items():
            if len(skill.quizzes[kind]) < minimum:
                raise SkillFileError(f"{where}: `Quiz: {kind}` needs at least {minimum} questions")
            if len(skill.quizzes[kind]) > MAX_QUESTIONS:
                raise SkillFileError(
                    f"{where}: `Quiz: {kind}` has more than {MAX_QUESTIONS} questions"
                )
    _check_cycles(tree)
    orders: dict[int, str] = {}
    for group in tree.groups:
        if group.order in orders:
            raise SkillFileError(
                f"{group.file}: order {group.order} is used by {orders[group.order]}"
            )
        orders[group.order] = group.file
        seen: set[str] = set()
        for target in group.targets:
            where = f"{group.file}:{target.line}"
            if target.skill not in tree.skills:
                raise SkillFileError(f"{where}: unknown skill {target.skill!r}")
            if target.skill in seen:
                raise SkillFileError(f"{where}: skill {target.skill!r} is listed twice")
            seen.add(target.skill)
        for skill in group.skills:
            if not group.is_core and skill.slug not in seen:
                raise SkillFileError(
                    f"{skill.file}:{skill.line}: skill {skill.slug!r} is not in this "
                    "direction's targets"
                )


def _check_cycles(tree: SkillTree) -> None:
    state: dict[str, int] = {}  # 1 = visiting, 2 = done

    def visit(slug: str, path: list[str]) -> None:
        if state.get(slug) == 2:
            return
        if state.get(slug) == 1:
            cycle = " -> ".join([*path[path.index(slug) :], slug])
            raise SkillFileError(f"prerequisite cycle: {cycle}")
        state[slug] = 1
        for required in tree.skills[slug].requires:
            visit(required, [*path, slug])
        state[slug] = 2

    for slug in tree.skills:
        visit(slug, [])


def parse_tree(files: dict[str, str]) -> SkillTree:
    """files maps a file name (e.g. `core.md`) to its text."""
    groups = []
    for name, text in sorted(files.items()):
        slug = Path(name).stem
        if not SLUG_RE.match(slug):
            raise SkillFileError(f"{name}: the file name must be a slug like `applied-llm.md`")
        groups.append(parse_group(text, name, slug))
    if not any(g.is_core for g in groups):
        raise SkillFileError(f"no {CORE_SLUG}.md")
    groups.sort(key=lambda g: g.order)
    tree = SkillTree(groups)
    _check_tree(tree)
    return tree


def load_tree(directory: Path) -> SkillTree:
    files = {
        path.name: path.read_text(encoding="utf-8")
        for path in directory.glob("*.md")
        if path.name != "README.md"
    }
    if not files:
        raise SkillFileError(f"{directory} has no skill files")
    return parse_tree(files)
