# AI Engineer Learning Tracker

Personal learning tracker for the transition from **Senior Ruby Backend Developer** to **Middle Applied AI / LLM Engineer**.

- **Duration:** 16 weeks
- **Load:** 40 hours per week (640 hours total)
- **Goal:** prepare for Middle Applied AI / LLM Engineer interviews and build a portfolio of production-oriented AI projects.

## Roadmap

The full plan lives in [`ai_engineer_16_week_roadmap.md`](ai_engineer_16_week_roadmap.md) (written in Ukrainian). It contains the target tech stack, the hour budget, a week-by-week plan with topics, materials, practical tasks and completion criteria, checkpoints, a weekly review template and the final Definition of Done.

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

## Skill tree

[`skills/`](skills/) describes what an AI engineer has to be able to do, per direction (Applied LLM, RAG, agents, eval, …). `skills/core.md` is the trunk shared by every direction; every other file is one direction with its Middle and Senior targets. Each skill has a description, sources, practical tasks, a project and two multiple-choice quizzes, in Ukrainian and English. The format is in [`skills/README.md`](skills/README.md); `uv run tracker check-skills` validates it.

| File | Direction | Own skills |
| --- | --- | --- |
| `core.md` | Core (trunk) | python, async-python, testing, backend-api, sql-postgres, docker-ci, ml-basics, llm-basics |
| `applied-llm.md` | Applied LLM / GenAI Engineer | llm-apis, prompt-engineering, structured-output, tool-calling, llm-reliability, llm-cost-latency |
| `rag.md` | RAG Engineer | embeddings, vector-search, chunking-ingestion, retrieval-quality, rag-pipelines |
| `agents.md` | AI Agents Engineer | agent-architecture, agent-memory, mcp, multi-agent |
| `eval.md` | LLM Evaluation Engineer | eval-design, llm-as-judge, eval-pipelines, online-eval |
| `ai-security.md` | AI Security Engineer | prompt-injection, guardrails, llm-data-privacy, red-teaming |
| `llmops.md` | LLMOps / AI Platform Engineer | llm-observability, llm-gateway, llm-release-management, kubernetes |
| `inference.md` | Inference / Model Serving Engineer | gpu-fundamentals, model-serving, quantization, inference-optimization |
| `fine-tuning.md` | Fine-tuning Engineer | hf-transformers, fine-tuning-data, peft-lora, preference-tuning |
| `ml-engineer.md` | ML Engineer | pytorch, classical-ml, experiment-tracking, ml-pipelines, model-monitoring |
| `data-for-ai.md` | Data Engineer for AI | data-pipelines, document-parsing, data-quality, synthetic-data |
| `multimodal.md` | Multimodal AI Engineer | computer-vision-basics, vision-language-models, image-generation, multimodal-retrieval |
| `voice.md` | Voice AI Engineer | audio-basics, speech-to-text, text-to-speech, realtime-voice |
| `ai-product.md` | AI Product Engineer | ai-product-discovery, ai-ux, ai-product-metrics, ai-unit-economics |
| `ai-solutions.md` | AI Solutions Engineer / Architect | requirements-scoping, ai-solution-architecture, enterprise-integration, ai-governance |

A direction's targets also name skills owned by other files (for example, the AI Security Engineer targets `tool-calling` and `eval-design`), so progress on one skill counts towards every direction that needs it.

A skill's level (0–4) comes only from evidence, strictly in order:

| Level | Evidence |
| --- | --- |
| 1 | Basic quiz passed (≥ 80%) |
| 2 | All practical tasks done |
| 3 | Project done, with a link to its code |
| 4 | Advanced quiz passed (≥ 80%) and a written explanation of at least 300 characters |

Readiness for a direction is the share of its Middle and Senior target levels covered by current levels.

## Tracker app

A small local web app (FastAPI, Jinja, SQLAlchemy 2.0 async, PostgreSQL) shows the plan, the skill tree, task progress and weekly reviews. Progress is measured by completed tasks and passed quizzes, not by hours spent; the planned hours stay as reference.

### Setup

Requires PostgreSQL and [uv](https://docs.astral.sh/uv/).

```bash
createdb ai_learning_tracker
uv sync
uv run tracker migrate   # apply Alembic migrations
uv run tracker import    # load the plan and the skill tree from skills/
uv run tracker serve     # http://127.0.0.1:8000
```

Configuration:

| Variable | Default |
| --- | --- |
| `DATABASE_URL` | `postgresql+asyncpg://localhost:5432/ai_learning_tracker` (a plain `postgresql://` URL also works) |
| `TRACKER_HOST`, `TRACKER_PORT` | `127.0.0.1`, `8000` (only `127.0.0.1` and `localhost` are accepted as the request `Host`) |

### Where the data lives

All data is in PostgreSQL. The roadmap and `skills/` Markdown are only the source of the content:

- **Plan content** (stages, weeks, sections, tasks, reference tables, directions, skills, targets, skill tasks, quiz questions) is loaded by `tracker import`.
- **Progress** (task state, week status, skill task state, quiz attempts, skill projects and explanations, practical projects, current stage, weekly reviews) is written by the app.

After pulling changes, run `uv run tracker migrate && uv run tracker import`: the import refreshes plan content such as the weekly review template.

To change the plan, edit the Markdown and run `tracker import` again. The import is idempotent and keeps progress: a task keeps its state while a task with the same text exists in a section with the same title in the same week; week status and tracker values are only taken from the file on the first import. It refuses to drop a week that has a review, and it fails instead of silently skipping plan content it cannot place (anything in chapter 3 outside a week's `###` subsections). For the skill tree, a skill keeps its quiz results, project and explanation while its slug stays, and a skill task keeps its state while its Ukrainian text stays; a removed skill with progress is reported as a warning. Quiz question and skill task ids change on every import, so reload open pages afterwards.

### Pages

- **Dashboard**: weeks done, plan task progress, current week, practical projects, current stage, Definition of Done, readiness per direction.
- **Skill tree**: readiness per direction and the graph of the trunk and directions; a direction page shows its skills as a graph; a skill page shows the path to level 4 with tasks, project, explanation and quizzes.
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
4. Move skills up the tree: take the quizzes, finish the tasks and projects, write the explanations.

Statuses: `Not started`, `In progress`, `Blocked`, `Done`.
