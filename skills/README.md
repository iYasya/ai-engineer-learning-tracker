# Skill tree content

Every `*.md` file in this folder (except this README) is one group of skills:

- `core.md` — the trunk: skills every direction builds on. It has no targets.
- any other file — a direction (a specialisation of the AI engineer role). The file name is its slug, e.g. `applied-llm.md`.

`uv run tracker import` loads the files into PostgreSQL; the app renders the tree only from the database. `uv run tracker check-skills` validates the files without a database. Portfolio projects live in `../portfolio/` (one file per project) and may list the skills they use by slug.

Content is bilingual: every text has a `uk:` line and an `en:` line. Technical terms and product names stay in English in both. A line without a `uk:`/`en:` prefix (allowed for list items and quiz options) is the same in both languages, e.g. `- [x] vLLM`. Inline Markdown (`code`, **bold**, links) is allowed in texts.

## Levels

A skill level (0–4) is never set by hand; it follows from the evidence:

| Level | Meaning | Evidence |
| --- | --- | --- |
| 1 | Understands the theory | `Quiz: basic` passed with ≥ 80% |
| 2 | Can implement following the docs | level 1 + every required task in `Tasks` checked |
| 3 | Can implement independently | level 2 + the `Project` marked done with a link to the code |
| 4 | Explains architecture, trade-offs and production limits | level 3 + `Quiz: advanced` passed with ≥ 80% + a written explanation |

A direction sets a Middle and a Senior target per skill. Readiness for a grade is `sum(min(level, target)) / sum(target)` over the direction's targets.

## Format

```markdown
# Applied LLM / GenAI Engineer

uk: Applied LLM / GenAI Engineer
en: Applied LLM / GenAI Engineer
order: 1

## Summary

uk: Будує LLM-фічі в продуктах: ...
en: Builds LLM features into products: ...

## Targets

| Skill | Middle | Senior |
| --- | --- | --- |
| python | 3 | 4 |
| llm-apis | 3 | 4 |

## Skill: llm-apis

uk: Робота з LLM API
en: Working with LLM APIs
requires: python, llm-basics

### Description

uk: ...
en: ...

### Sources

- [Anthropic: Messages API](https://platform.claude.com/docs/en/api/messages)

### Tasks

- uk: Викликати Messages API з `system` prompt і порахувати token usage.
  en: Call the Messages API with a `system` prompt and record token usage.
- Same text in both languages.
- uk: (Опційно) Задача, без якої можна отримати рівень 2.
  en: (Optional) A task that level 2 does not need.

A task that starts with `(Опційно)` / `(Optional)` (in both languages) is optional: it is not counted toward level 2.

### Project

uk: ...
en: ...

### Quiz: basic

#### 1

uk: Питання?
en: Question?

- [ ] uk: Неправильна відповідь
  en: Wrong answer
- [x] uk: Правильна відповідь
  en: Correct answer
- [ ] `max_tokens`

why.uk: Пояснення, яке показується після відповіді (необовʼязково).
why.en: The explanation shown after answering (optional).

### Quiz: advanced

#### 1
...
```

Rules the importer enforces:

- `# ` title block: `uk:`, `en:`, `order:` (a unique number; core is 0).
- A direction has `## Summary` and `## Targets`; `core.md` has neither summary nor targets.
- Targets: `| skill-slug | Middle | Senior |` with `0 <= Middle <= Senior <= 4` and `Senior >= 1`. A target may name a skill from any file; every skill defined in a direction file must be in its targets. Middle 0 marks a Senior-only skill.
- Skill slugs are unique across all files; `requires:` names skills from any file; no cycles.
- Every skill has all six subsections, at least one source, at least 2 required tasks, at least 5 basic and 3 advanced questions.

A quiz is a pool: one attempt asks a random sample of 8 basic or 5 advanced questions (`QUIZ_SIZE` in `tracker/skills.py`), or the whole pool when it is smaller. Aim for a pool of 15 basic and 10 advanced questions, so attempts differ.
- A question has 3–5 options and exactly one `[x]`.
- `<!-- comments -->` on their own lines are ignored; a comment inside a line of text is an error, so content cannot contain a literal `<!--`.
- A section, subsection or `requires:` entry may not repeat.

Progress survives re-imports: a skill keeps its quiz results, project and explanation while its slug stays; a task keeps its state while a task with the same Ukrainian text stays in the same skill.
