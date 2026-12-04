"""Reads the roadmap Markdown file into a domain model; used by the importer."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from tracker.markdown import (
    CodeBlock,
    Item,
    Paragraph,
    Section,
    Table,
    TableRow,
    parse_document,
)

STATUSES = ("Not started", "In progress", "Blocked", "Done")

WEEK_RE = re.compile(r"^Тиждень (\d+) --- (.+)$")
STAGE_RE = re.compile(r"^Етап (\d+) --- (.+)$")
PLAN_RE = re.compile(r"^\*\*План:\*\* (\d+(?:[.,]\d+)?) годин")
STATUS_RE = re.compile(r"^(\*\*Статус:\*\* )(.*?)(\\?)$")

TRACKER_SECTION = "Трекер прогресу"
TRACKER_PROJECTS = "Завершено практичних проєктів"
TRACKER_STAGE = "Поточний етап"

PLAN_CHAPTER_PREFIX = "3."
DOD_CHAPTER_PREFIX = "8."
COMPETENCY_HEADER = "Компетенція"
SCALE_HEADER = "Бал"
CHECKPOINT_HEADER = "Тиждень"
ACTIVITY_HEADER = "Активність"
REVIEW_MARKER = "Weekly Review"
MAX_SCORE = 4


@dataclass
class Week:
    number: int
    title: str
    stage: int
    line: int
    plan_hours: float
    status: str
    sections: list[Section] = field(default_factory=list)

    @property
    def tasks(self) -> list[Item]:
        return [item for section in self.sections for item in section.tasks()]

    @property
    def done(self) -> int:
        return sum(1 for item in self.tasks if item.checked)

    @property
    def total(self) -> int:
        return len(self.tasks)


@dataclass
class Stage:
    number: int
    title: str
    line: int
    weeks: list[Week] = field(default_factory=list)

    @property
    def done(self) -> int:
        return sum(week.done for week in self.weeks)

    @property
    def total(self) -> int:
        return sum(week.total for week in self.weeks)


@dataclass
class Competency:
    name: str
    current: int
    target: int
    row: TableRow


@dataclass
class TrackerRow:
    name: str
    value: str
    row: TableRow


@dataclass
class Roadmap:
    lines: list[str]
    sections: list[Section]
    stages: list[Stage]
    weeks: list[Week]

    # --- lookups -----------------------------------------------------------

    def week(self, number: int) -> Week | None:
        return next((w for w in self.weeks if w.number == number), None)

    def stage_of(self, week: Week) -> Stage | None:
        return next((s for s in self.stages if s.number == week.stage), None)

    def chapter(self, prefix: str) -> list[Section]:
        """A level-1 section whose title starts with prefix, plus its subsections."""
        for index, section in enumerate(self.sections):
            if section.level == 1 and section.title.startswith(prefix):
                result = [section]
                for child in self.sections[index + 1 :]:
                    if child.level <= 1:
                        break
                    result.append(child)
                return result
        return []

    def _table(self, first_header: str) -> Table | None:
        for section in self.sections:
            for table in section.tables():
                if table.header and table.header[0] == first_header:
                    return table
        return None

    @property
    def title(self) -> str:
        return self.sections[0].title if self.sections else ""

    @property
    def subtitle(self) -> str:
        if len(self.sections) > 1 and self.sections[1].level == 2:
            return self.sections[1].title
        return ""

    @property
    def tracker_table(self) -> Table | None:
        for section in self.sections:
            if section.title == TRACKER_SECTION:
                tables = section.tables()
                return tables[0] if tables else None
        return None

    @property
    def tracker(self) -> dict[str, TrackerRow]:
        table = self.tracker_table
        if table is None:
            return {}
        return {
            row.cells[0]: TrackerRow(name=row.cells[0], value=row.cells[1], row=row)
            for row in table.rows
            if len(row.cells) >= 2
        }

    @property
    def competency_table(self) -> Table | None:
        return self._table(COMPETENCY_HEADER)

    @property
    def competencies(self) -> list[Competency]:
        table = self.competency_table
        if table is None:
            return []
        result = []
        for row in table.rows:
            try:
                result.append(Competency(row.cells[0], int(row.cells[1]), int(row.cells[2]), row))
            except (IndexError, ValueError):
                continue
        return result

    @property
    def score_scale(self) -> dict[int, str]:
        table = self._table(SCALE_HEADER)
        if table is None:
            return {}
        return {int(row.cells[0]): row.cells[1] for row in table.rows if row.cells[0].isdigit()}

    @property
    def checkpoints(self) -> dict[int, str]:
        table = self._table(CHECKPOINT_HEADER)
        if table is None:
            return {}
        return {int(row.cells[0]): row.cells[1] for row in table.rows if row.cells[0].isdigit()}

    @property
    def categories(self) -> dict[str, float]:
        """Recommended weekly hours per activity, from the typical-week table."""
        table = self._table(ACTIVITY_HEADER)
        if table is None:
            return {}
        result = {}
        for row in table.rows:
            name, hours = row.cells[0], row.cells[1]
            if name.startswith("**"):
                continue
            try:
                result[name] = float(hours)
            except ValueError:
                continue
        return result

    @property
    def review_template(self) -> str:
        for section in self.sections:
            for block in section.blocks:
                if isinstance(block, CodeBlock) and REVIEW_MARKER in block.text:
                    return block.text
        return f"## {REVIEW_MARKER} — Week N\n"

    @property
    def dod(self) -> list[Item]:
        return [item for s in self.chapter(DOD_CHAPTER_PREFIX) for item in s.tasks()]


def _number(text: str) -> float:
    return float(text.replace(",", "."))


def parse_roadmap(lines: list[str]) -> Roadmap:
    sections = parse_document(lines)
    stages: list[Stage] = []
    weeks: list[Week] = []
    current_week: Week | None = None
    for section in sections:
        if section.level <= 2:
            current_week = None
        if section.level == 2 and (m := STAGE_RE.match(section.title)):
            stages.append(Stage(number=int(m.group(1)), title=m.group(2), line=section.line))
            continue
        if section.level == 2 and (m := WEEK_RE.match(section.title)):
            current_week = _parse_week(
                lines, section, int(m.group(1)), m.group(2), stages[-1].number if stages else 0
            )
            weeks.append(current_week)
            if stages:
                stages[-1].weeks.append(current_week)
            continue
        if current_week is not None and section.level == 3:
            current_week.sections.append(section)
    return Roadmap(lines=lines, sections=sections, stages=stages, weeks=weeks)


def _parse_week(lines: list[str], section: Section, number: int, title: str, stage: int) -> Week:
    week = Week(
        number=number,
        title=title,
        stage=stage,
        line=section.line,
        plan_hours=0,
        status=STATUSES[0],
    )
    for idx in range(section.line + 1, section.end):
        line = lines[idx]
        if m := PLAN_RE.match(line):
            week.plan_hours = _number(m.group(1))
        elif m := STATUS_RE.match(line):
            week.status = m.group(2).strip()
    # Keep only blocks that are not the plan/status metadata paragraph.
    section.blocks = [
        block
        for block in section.blocks
        if not (isinstance(block, Paragraph) and block.parts and PLAN_RE.match(block.parts[0]))
    ]
    if section.blocks:
        intro = Section(
            level=3, title="", line=section.line, end=section.end, blocks=section.blocks
        )
        week.sections.append(intro)
    return week
