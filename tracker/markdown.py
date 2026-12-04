"""Parser for the pandoc-flavoured Markdown used by the roadmap file.

Only the constructs that appear in the roadmap are supported: ATX headings,
paragraphs with hard line breaks, bullet / ordered / task lists, fenced code,
block quotes, horizontal rules, and pandoc simple and multiline tables.

Every block keeps the index of its source line, so import errors can point
at the place in the file.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

HEADING_RE = re.compile(r"^(#{1,6}) +(.+?)\s*$")
TASK_RE = re.compile(r"^-   \[([ xX])\] (.*)$")
BULLET_RE = re.compile(r"^-   (.*)$")
ORDERED_RE = re.compile(r"^(\d+)\.\s+(.*)$")
CONTINUATION_RE = re.compile(r"^ {4}\S")
FENCE = "```"
HR_RE = re.compile(r"^-{20,}\s*$")
TABLE_EDGE_RE = re.compile(r"^\s+-{10,}\s*$")
DASH_LINE_RE = re.compile(r"^\s*-+(?:\s+-+)+\s*$")


@dataclass
class Item:
    line: int
    text: str
    checked: bool | None = None  # None for a plain list item

    @property
    def is_task(self) -> bool:
        return self.checked is not None


@dataclass
class ListBlock:
    line: int
    ordered: bool
    items: list[Item]
    kind: str = "list"


@dataclass
class Paragraph:
    line: int
    parts: list[str]  # one entry per hard line break
    kind: str = "paragraph"


@dataclass
class TableRow:
    line: int  # first source line of the row
    cells: list[str]


@dataclass
class Table:
    line: int
    spans: list[tuple[int, int]]  # [start, end) of each dash run under the header
    header: list[str]
    rows: list[TableRow]
    multiline: bool
    kind: str = "table"


@dataclass
class CodeBlock:
    line: int
    lang: str
    text: str
    kind: str = "code"


@dataclass
class Quote:
    line: int
    text: str
    kind: str = "quote"


@dataclass
class Rule:
    line: int
    kind: str = "rule"


Block = ListBlock | Paragraph | Table | CodeBlock | Quote | Rule


@dataclass
class Section:
    level: int
    title: str
    line: int
    end: int  # first line after the section body
    blocks: list[Block] = field(default_factory=list)

    def tasks(self) -> list[Item]:
        return [
            item
            for block in self.blocks
            if isinstance(block, ListBlock)
            for item in block.items
            if item.is_task
        ]

    def tables(self) -> list[Table]:
        return [block for block in self.blocks if isinstance(block, Table)]


def dash_spans(line: str) -> list[tuple[int, int]]:
    return [(m.start(), m.end()) for m in re.finditer(r"-+", line)]


def _column_slice(line: str, spans: list[tuple[int, int]], col: int) -> str:
    start = spans[col][0]
    end = spans[col + 1][0] if col + 1 < len(spans) else len(line)
    return line[start:end]


def slice_cells(line: str, spans: list[tuple[int, int]]) -> list[str]:
    return [_column_slice(line, spans, col).strip() for col in range(len(spans))]


def _merge_cells(lines: list[str], spans: list[tuple[int, int]]) -> list[str]:
    columns: list[list[str]] = [[] for _ in spans]
    for line in lines:
        for col, cell in enumerate(slice_cells(line, spans)):
            if cell:
                columns[col].append(cell)
    return [" ".join(parts) for parts in columns]


def _list_start(line: str) -> tuple[str, bool | None, str] | None:
    if m := TASK_RE.match(line):
        return "task", m.group(1).lower() == "x", m.group(2)
    if m := BULLET_RE.match(line):
        return "bullet", None, m.group(1)
    if m := ORDERED_RE.match(line):
        return "ordered", None, m.group(2)
    return None


def _join_paragraph(chunk: list[str]) -> list[str]:
    parts: list[str] = []
    current: list[str] = []
    for raw in chunk:
        text = raw.strip()
        if text.endswith("\\"):
            current.append(text[:-1].rstrip())
            parts.append(" ".join(current))
            current = []
        else:
            current.append(text)
    if current:
        parts.append(" ".join(current))
    return parts


def _parse_list(lines: list[str], i: int, end: int) -> tuple[ListBlock, int]:
    first = _list_start(lines[i])
    assert first is not None
    ordered = first[0] == "ordered"
    block = ListBlock(line=i, ordered=ordered, items=[])
    while i < end:
        start = _list_start(lines[i])
        if start is None or (start[0] == "ordered") != ordered:
            break
        kind, checked, text = start
        parts = [text]
        j = i + 1
        while j < end and CONTINUATION_RE.match(lines[j]):
            parts.append(lines[j].strip())
            j += 1
        block.items.append(Item(line=i, text=" ".join(parts), checked=checked))
        i = j
    return block, i


def _parse_simple_table(lines: list[str], i: int, j: int) -> Table:
    spans = dash_spans(lines[i + 1])
    return Table(
        line=i,
        spans=spans,
        header=slice_cells(lines[i], spans),
        rows=[TableRow(line=k, cells=slice_cells(lines[k], spans)) for k in range(i + 2, j)],
        multiline=False,
    )


def _parse_multiline_table(lines: list[str], top: int, bottom: int) -> Table:
    k = top + 1
    header_lines: list[str] = []
    while k < bottom and not DASH_LINE_RE.match(lines[k]):
        header_lines.append(lines[k])
        k += 1
    spans = dash_spans(lines[k]) if k < bottom else dash_spans(lines[top])
    rows: list[TableRow] = []
    group: list[str] = []
    group_start = k + 1
    for idx in range(k + 1, bottom):
        if lines[idx].strip():
            if not group:
                group_start = idx
            group.append(lines[idx])
        elif group:
            rows.append(TableRow(line=group_start, cells=_merge_cells(group, spans)))
            group = []
    if group:
        rows.append(TableRow(line=group_start, cells=_merge_cells(group, spans)))
    return Table(
        line=top,
        spans=spans,
        header=_merge_cells(header_lines, spans),
        rows=rows,
        multiline=True,
    )


def parse_blocks(lines: list[str], start: int, end: int) -> list[Block]:
    blocks: list[Block] = []
    i = start
    while i < end:
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith(FENCE):
            j = i + 1
            while j < end and not lines[j].startswith(FENCE):
                j += 1
            lang = line[len(FENCE) :].strip()
            blocks.append(CodeBlock(line=i, lang=lang, text="\n".join(lines[i + 1 : j])))
            i = j + 1
            continue
        if HR_RE.match(line):
            blocks.append(Rule(line=i))
            i += 1
            continue
        if TABLE_EDGE_RE.match(line):
            j = i + 1
            while j < end and not TABLE_EDGE_RE.match(lines[j]):
                j += 1
            blocks.append(_parse_multiline_table(lines, i, j))
            i = j + 1
            continue
        if _list_start(line):
            block, i = _parse_list(lines, i, end)
            blocks.append(block)
            continue
        if line.startswith(">"):
            j = i
            parts: list[str] = []
            while j < end and lines[j].startswith(">"):
                parts.append(lines[j][1:].strip())
                j += 1
            blocks.append(Quote(line=i, text=" ".join(parts)))
            i = j
            continue
        j = i
        while j < end and lines[j].strip() and not (j > i and _list_start(lines[j])):
            j += 1
        chunk = lines[i:j]
        if len(chunk) >= 2 and DASH_LINE_RE.match(chunk[1]):
            blocks.append(_parse_simple_table(lines, i, j))
        else:
            blocks.append(Paragraph(line=i, parts=_join_paragraph(chunk)))
        i = j
    return blocks


def parse_document(lines: list[str]) -> list[Section]:
    """Split the document into a flat list of sections, one per heading."""
    headings: list[tuple[int, int, str]] = []
    in_fence = False
    for idx, line in enumerate(lines):
        if line.startswith(FENCE):
            in_fence = not in_fence
            continue
        if not in_fence and (m := HEADING_RE.match(line)):
            headings.append((idx, len(m.group(1)), m.group(2)))

    sections: list[Section] = []
    for n, (idx, level, title) in enumerate(headings):
        end = headings[n + 1][0] if n + 1 < len(headings) else len(lines)
        sections.append(
            Section(
                level=level,
                title=title,
                line=idx,
                end=end,
                blocks=parse_blocks(lines, idx + 1, end),
            )
        )
    return sections
