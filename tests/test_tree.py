from tracker import tree as t


def test_levels_count_only_in_order() -> None:
    e = t.Evidence(tasks_total=3)
    assert e.level == 0 and e.next_step == t.STEP_BASIC_QUIZ
    e.basic = (4, 5)  # 80% passes
    assert e.level == 1
    e.tasks_done = 3
    e.project_done = True
    assert e.level == 3
    e.advanced = (3, 3)
    assert e.level == 3  # the explanation is still missing
    e.explanation_length = t.MIN_EXPLANATION
    assert e.level == 4 and e.next_step is None
    e.basic = (3, 5)  # a later step does not count without the earlier ones
    assert e.level == 0


def test_tasks_step_needs_tasks() -> None:
    assert not t.Evidence(basic=(5, 5)).step_done(t.STEP_TASKS)


def test_best_score_uses_the_ratio() -> None:
    assert t.best_score([(3, 5), (4, 4), (5, 6)]) == (4, 4)
    assert t.best_score([]) is None
    assert not t.passed(None)


def test_readiness() -> None:
    r = t.readiness([(3, 3, 4), (1, 2, 4), (0, 0, 2)])
    assert r == t.Readiness(middle=80, senior=40)  # (3+1+0)/5, (3+1+0)/10
    assert t.readiness([(4, 3, 4)]) == t.Readiness(100, 100)
    # 199/200 is not done yet: floor, never round up to 100%.
    assert t.readiness([(4, 4, 4)] * 49 + [(3, 4, 4)]) == t.Readiness(99, 99)


def test_closure_and_layout() -> None:
    requires = {"c": ["a", "b"], "b": ["a"], "d": ["c"]}
    assert t.closure(["d"], requires) == ["d", "c", "a", "b"]
    layout = t.layout(["a", "b", "c", "d", "x"], requires)
    assert [layout.nodes[k].layer for k in "abcdx"] == [0, 1, 2, 3, 0]
    assert {(e.source, e.target) for e in layout.edges} == {
        ("a", "c"),
        ("b", "c"),
        ("a", "b"),
        ("c", "d"),
    }
    assert layout.nodes["b"].y > layout.nodes["a"].y
    assert layout.width >= 2 * t.NODE_W and layout.height > 3 * t.NODE_H


def test_layout_wraps_wide_layers() -> None:
    keys = ["root", *"abcdefg"]
    requires = {k: ["root"] for k in "abcdefg"}
    flat = t.layout(keys, requires)
    wrapped = t.layout(keys, requires, max_row=3)
    assert len({flat.nodes[k].y for k in "abcdefg"}) == 1
    assert len({wrapped.nodes[k].y for k in "abcdefg"}) == 3  # 3 + 3 + 1
    assert wrapped.width < flat.width and wrapped.height > flat.height
    assert all(wrapped.nodes[k].layer == 1 for k in "abcdefg")


def test_wrap() -> None:
    assert t.wrap("Python") == ["Python"]
    assert t.wrap("Working with large language model provider APIs in production") == [
        "Working with large",
        "language model provider…",
    ]
