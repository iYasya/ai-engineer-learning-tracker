"""Skill levels, direction readiness and graph layout. Pure functions, no database."""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field

PASS_RATIO = 0.8
MIN_EXPLANATION = 300  # characters
MAX_LEVEL = 4
# A skill can be taken up once every prerequisite reaches this level
# ("can implement following the docs").
AVAILABLE_FROM = 2

# Steps a skill goes through, in order; each one unlocks the next level.
STEP_BASIC_QUIZ = "basic_quiz"
STEP_TASKS = "tasks"
STEP_PROJECT = "project"
STEP_ADVANCED = "advanced"  # advanced quiz + explanation
STEPS = (STEP_BASIC_QUIZ, STEP_TASKS, STEP_PROJECT, STEP_ADVANCED)


def passed(score: tuple[int, int] | None) -> bool:
    """A quiz score (correct, total) passes at PASS_RATIO or more."""
    return score is not None and score[1] > 0 and score[0] >= PASS_RATIO * score[1]


def best_score(attempts: Iterable[tuple[int, int]]) -> tuple[int, int] | None:
    best = None
    for correct, total in attempts:
        if total and (best is None or correct / total > best[0] / best[1]):
            best = (correct, total)
    return best


@dataclass
class Evidence:
    """What has been done for one skill."""

    basic: tuple[int, int] | None = None  # best basic quiz score
    advanced: tuple[int, int] | None = None  # best advanced quiz score
    tasks_done: int = 0
    tasks_total: int = 0
    project_done: bool = False
    explanation_length: int = 0

    @property
    def started(self) -> bool:
        """Any evidence at all, even a failed quiz or one checked task."""
        return bool(
            self.basic
            or self.advanced
            or self.tasks_done
            or self.project_done
            or self.explanation_length
        )

    @property
    def explanation_ok(self) -> bool:
        return self.explanation_length >= MIN_EXPLANATION

    def step_done(self, step: str) -> bool:
        if step == STEP_BASIC_QUIZ:
            return passed(self.basic)
        if step == STEP_TASKS:
            return self.tasks_total > 0 and self.tasks_done >= self.tasks_total
        if step == STEP_PROJECT:
            return self.project_done
        if step == STEP_ADVANCED:
            return passed(self.advanced) and self.explanation_ok
        raise ValueError(step)

    @property
    def level(self) -> int:
        """Levels count only in order: a level needs every step before it."""
        level = 0
        for step in STEPS:
            if not self.step_done(step):
                break
            level += 1
        return level

    @property
    def next_step(self) -> str | None:
        return STEPS[self.level] if self.level < MAX_LEVEL else None


@dataclass(frozen=True)
class Readiness:
    middle: int  # percent
    senior: int


def readiness(targets: Iterable[tuple[int, int, int]]) -> Readiness:
    """targets: (level, middle target, senior target) per skill of a direction."""
    sums = [0, 0, 0, 0]  # middle got, middle need, senior got, senior need
    for level, middle, senior in targets:
        sums[0] += min(level, middle)
        sums[1] += middle
        sums[2] += min(level, senior)
        sums[3] += senior

    def pct(got: int, need: int) -> int:
        return 100 * got // need if need else 100  # floor: never show 100% before it is reached

    return Readiness(pct(sums[0], sums[1]), pct(sums[2], sums[3]))


# --- graph layout -------------------------------------------------------------

NODE_W, NODE_H = 184, 58
GAP_X, GAP_Y = 22, 56
PAD = 12


@dataclass
class Node:
    key: str
    layer: int = 0
    order: float = 0
    x: float = 0
    y: float = 0


@dataclass
class Edge:
    source: str  # the prerequisite
    target: str

    path: str = ""


@dataclass
class Layout:
    nodes: dict[str, Node]
    edges: list[Edge]
    width: float = 0
    height: float = 0
    node_w: int = NODE_W
    node_h: int = NODE_H
    layers: list[list[str]] = field(default_factory=list)


def closure(roots: Iterable[str], requires: Mapping[str, Sequence[str]]) -> list[str]:
    """roots plus everything they transitively require, roots first."""
    result: list[str] = []
    seen: set[str] = set()
    stack = list(roots)[::-1]
    while stack:
        key = stack.pop()
        if key in seen:
            continue
        seen.add(key)
        result.append(key)
        stack.extend(reversed(requires.get(key, ())))
    return result


def layout(
    keys: Sequence[str], requires: Mapping[str, Sequence[str]], max_row: int | None = None
) -> Layout:
    """Layered top-down layout: a node sits one layer below its deepest prerequisite.

    keys give the initial order inside a layer; one barycentre pass then pulls
    each node towards its prerequisites to reduce crossings. With max_row, a
    layer wider than that wraps onto several rows, so a big tree grows down
    instead of sideways.
    """
    nodes = {key: Node(key) for key in keys}
    inside = {key: [r for r in requires.get(key, ()) if r in nodes] for key in keys}

    depth: dict[str, int] = {}

    def layer_of(key: str) -> int:
        if key not in depth:
            depth[key] = 1 + max((layer_of(r) for r in inside[key]), default=-1)
        return depth[key]

    layers: list[list[str]] = []
    for index, key in enumerate(keys):
        node = nodes[key]
        node.layer = layer_of(key)
        node.order = index
        while len(layers) <= node.layer:
            layers.append([])
        layers[node.layer].append(key)
    for row in layers:
        row.sort(key=lambda k: nodes[k].order)
        for position, key in enumerate(row):
            nodes[key].order = position
    for row in layers[1:]:
        for key in row:
            parents = inside[key]
            if parents:
                nodes[key].order = sum(nodes[p].order for p in parents) / len(parents)
        row.sort(key=lambda k: nodes[k].order)
        for position, key in enumerate(row):
            nodes[key].order = position

    rows: list[list[str]] = []
    for row in layers:
        step = max_row or len(row) or 1
        rows.extend(row[i : i + step] for i in range(0, len(row), step))
    widest = max((len(row) for row in rows), default=0)
    width = PAD * 2 + widest * NODE_W + max(widest - 1, 0) * GAP_X
    for index, row in enumerate(rows):
        row_width = len(row) * NODE_W + max(len(row) - 1, 0) * GAP_X
        left = (width - row_width) / 2
        for position, key in enumerate(row):
            nodes[key].x = left + position * (NODE_W + GAP_X)
            nodes[key].y = PAD + index * (NODE_H + GAP_Y)

    edges = []
    for key in keys:
        for required in inside[key]:
            a, b = nodes[required], nodes[key]
            x1, y1 = a.x + NODE_W / 2, a.y + NODE_H
            x2, y2 = b.x + NODE_W / 2, b.y
            bend = max((y2 - y1) / 2, GAP_Y / 2)
            path = (
                f"M{x1:.0f},{y1:.0f} C{x1:.0f},{y1 + bend:.0f} "
                f"{x2:.0f},{y2 - bend:.0f} {x2:.0f},{y2:.0f}"
            )
            edges.append(Edge(required, key, path))
    height = PAD * 2 + len(rows) * NODE_H + max(len(rows) - 1, 0) * GAP_Y
    return Layout(nodes, edges, width, height, layers=layers)


def wrap(text: str, width: int = 24, lines: int = 2) -> list[str]:
    """Split a label into at most `lines` lines of about `width` characters."""
    words = text.split()
    result: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if len(candidate) <= width or not current:
            current = candidate
        else:
            result.append(current)
            current = word
    if current:
        result.append(current)
    if len(result) > lines:
        result = result[:lines]
        result[-1] = result[-1][: width - 1].rstrip() + "…"
    return [line if len(line) <= width + 4 else line[: width + 3] + "…" for line in result]
