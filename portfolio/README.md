# Portfolio content

Every `*.md` file in this folder (except this README) is loaded by `uv run tracker import`; `uv run tracker check-skills` validates them together with the skill tree.

- `common.md` holds the requirements every project shares and the job search checklist.
- Any other file is one portfolio project. The file name is its slug, e.g. `enterprise-knowledge-assistant.md`. A project keeps its repository link and checklist state across imports while its slug stays.

Texts are bilingual like in `skills/`: a `uk:` line and an `en:` line, or one language-neutral line for a list item.

## `common.md`

```markdown
# Portfolio

## Common requirements

- uk: ...
  en: ...

## Job search

- uk: ...
  en: ...
```

## A project file

```markdown
# Enterprise Knowledge Assistant

uk: Enterprise Knowledge Assistant
en: Enterprise Knowledge Assistant
order: 1
skills: rag-pipelines, retrieval-quality

## Description

uk: ...
en: ...

## Requirements

- uk: ...
  en: ...
- Reranking
```

- `order:` sets the position on the portfolio page; every project has a different number.
- `skills:` (optional) lists the skill slugs from `skills/` the project uses.
