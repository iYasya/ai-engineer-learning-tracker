# AI Engineer Learning Tracker

Personal learning tracker for the transition from **Senior Ruby Backend Developer** to **Middle Applied AI / LLM Engineer**.

- **Duration:** 16 weeks
- **Load:** 40 hours per week (640 hours total)
- **Goal:** prepare for Middle Applied AI / LLM Engineer interviews and build a portfolio of production-oriented AI projects.

## Roadmap

The full plan lives in [`ai_engineer_16_week_roadmap.md`](ai_engineer_16_week_roadmap.md) (written in Ukrainian). It contains the target tech stack, the hour budget, a week-by-week plan with topics, materials, practical tasks and completion criteria, checkpoints, a competency tracker, a weekly review template and the final Definition of Done.

| Stage | Weeks | Focus |
| --- | --- | --- |
| 1. Python for Backend Engineers | 1–2 | Python language, typing, asyncio, Python backend and architecture |
| 2. ML & LLM Fundamentals | 3–4 | Machine learning, neural networks, transformers, embeddings |
| 3. LLM Engineering | 5–6 | LLM APIs, prompt engineering, function calling, LLM integration |
| 4. RAG Engineering | 7–9 | Basic and advanced RAG, RAG evaluation, production RAG |
| 5. AI Agents & MCP | 10–12 | LangGraph agents, Model Context Protocol, multi-agent systems |
| 6. Evaluation, Security & Reliability | 13 | Production AI quality, security audit, reliability |
| 7. Infrastructure & Deployment | 14 | Production infrastructure, deploying AI applications |
| 8. Portfolio & Interview Prep | 15–16 | Portfolio projects, interview preparation, system design |

## Tracker app

A small local web app (FastAPI, Jinja, SQLAlchemy 2.0 async, PostgreSQL) shows the plan, task progress and weekly reviews. Progress is measured by completed tasks, not by hours spent; the planned hours stay as reference.

### Setup

Requires PostgreSQL and [uv](https://docs.astral.sh/uv/).

```bash
createdb ai_learning_tracker
uv sync
uv run tracker migrate   # apply Alembic migrations
uv run tracker import    # load the plan from ai_engineer_16_week_roadmap.md
uv run tracker serve     # http://127.0.0.1:8000
```

Configuration:

| Variable | Default |
| --- | --- |
| `DATABASE_URL` | `postgresql+asyncpg://localhost:5432/ai_learning_tracker` (a plain `postgresql://` URL also works) |
| `TRACKER_HOST`, `TRACKER_PORT` | `127.0.0.1`, `8000` (only `127.0.0.1` and `localhost` are accepted as the request `Host`) |

### Where the data lives

All data is in PostgreSQL. The roadmap Markdown is only the source of the plan:

- **Plan content** (stages, weeks, sections, tasks, reference tables, competency targets) is loaded by `tracker import`.
- **Progress** (task state, week status, competency scores, practical projects, current stage, weekly reviews) is written by the app.

After pulling changes, run `uv run tracker migrate && uv run tracker import`: the import refreshes plan content such as the weekly review template.

To change the plan, edit the Markdown and run `tracker import` again. The import is idempotent and keeps progress: a task keeps its state while a task with the same text exists in a section with the same title in the same week; week status, scores and tracker values are only taken from the file on the first import. It refuses to drop a week that has a review, and it fails instead of silently skipping plan content it cannot place (anything in chapter 3 outside a week's `###` subsections). A removed competency is reported as a warning together with its score.

### Pages

- **Dashboard**: weeks done, plan task progress, current week, practical projects, current stage, Definition of Done, competency scores (0–4 against the target).
- **Plan**: stages and weeks with status, checkpoint, task progress and planned hours.
- **Week**: topics, materials, practical task and completion criteria as checkboxes, week status, planned hours and the weekly review.
- **Reference**: the rest of the roadmap (stack, hour budget, checkpoints, rules, Definition of Done).

The interface is available in Ukrainian and English; the roadmap content stays in Ukrainian.

### Development

Tests run against a separate database:

```bash
createdb ai_learning_tracker_test   # or set TEST_DATABASE_URL
uv run pytest
uv run ruff check . && uv run ruff format --check .
```

Schema changes: edit `tracker/models.py`, then `uv run alembic revision --autogenerate -m "..."` and review the generated migration.

## How to use the plan

1. Before each week, review its goals and plan the 40 hours.
2. Tick tasks only after the work is actually done.
3. At the end of the week, go through the completion criteria, set the week status and fill in the weekly review.
4. Update competency scores after each stage.

Statuses: `Not started`, `In progress`, `Blocked`, `Done`.
