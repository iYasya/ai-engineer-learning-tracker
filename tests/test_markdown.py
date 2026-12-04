from tracker.markdown import ListBlock, Paragraph, Table, parse_blocks

SIMPLE_TABLE = [
    "  Метрика                                      Значення",
    "  ------------------------------- ---------------------",
    "  Заплановано годин                                 640",
    "  Поточний етап                     Python fundamentals",
]

MULTILINE_TABLE = [
    "  -------------------------------------",
    "  Категорія     Технології  Пріоритет",
    "  ------------- ----------- -----------",
    "  Мова          Python 3,   Обов'язково",
    "                typing      ",
    "",
    "  Backend       FastAPI     Бажано",
    "  -------------------------------------",
]


def test_simple_table() -> None:
    [table] = parse_blocks(SIMPLE_TABLE, 0, len(SIMPLE_TABLE))
    assert isinstance(table, Table)
    assert table.header == ["Метрика", "Значення"]
    assert [row.cells for row in table.rows] == [
        ["Заплановано годин", "640"],
        ["Поточний етап", "Python fundamentals"],
    ]


def test_multiline_table_joins_wrapped_cells() -> None:
    [table] = parse_blocks(MULTILINE_TABLE, 0, len(MULTILINE_TABLE))
    assert isinstance(table, Table)
    assert table.multiline
    assert table.header == ["Категорія", "Технології", "Пріоритет"]
    assert [row.cells for row in table.rows] == [
        ["Мова", "Python 3, typing", "Обов'язково"],
        ["Backend", "FastAPI", "Бажано"],
    ]


def test_lists_and_paragraphs() -> None:
    lines = [
        "**План:** 40 годин\\",
        "**Статус:** Not started",
        "",
        "-   [ ] First task",
        "    continues here.",
        "-   [x] Done task.",
        "",
        "1.  One.",
        "2.  Two.",
    ]
    paragraph, tasks, ordered = parse_blocks(lines, 0, len(lines))
    assert isinstance(paragraph, Paragraph)
    assert paragraph.parts == ["**План:** 40 годин", "**Статус:** Not started"]
    assert isinstance(tasks, ListBlock)
    assert [(i.line, i.text, i.checked) for i in tasks.items] == [
        (3, "First task continues here.", False),
        (5, "Done task.", True),
    ]
    assert isinstance(ordered, ListBlock)
    assert ordered.ordered
    assert [i.text for i in ordered.items] == ["One.", "Two."]
