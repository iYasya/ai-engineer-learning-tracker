# AI Engineer Learning Tracker

Personal learning tracker for the transition from **Senior Ruby Backend Developer** to **Middle Applied AI / LLM Engineer**.

- **Goal:** prepare for Middle Applied AI / LLM Engineer interviews and build a portfolio of production-oriented AI projects.
- **Pace:** not tied to weeks or hours. Progress is the evidence of work done: quizzes passed, tasks, projects and explanations.

## Skill tree

[`skills/`](skills/) describes what an AI engineer has to be able to do, per direction (Applied LLM, RAG, agents, eval, …). `skills/core.md` is the trunk shared by every direction; every other file is one direction with its Middle and Senior targets. Each skill has a description, sources, practical tasks, a project and two multiple-choice quizzes, in Ukrainian and English. The format is in [`skills/README.md`](skills/README.md); `uv run tracker check-skills` validates it.

| File | Direction | Own skills |
| --- | --- | --- |
| `core.md` | Core (trunk) | python, async-python, testing, backend-api, api-design, sql-postgres, docker-ci, messaging-event-driven, ml-basics, llm-basics, ai-system-design, algorithms, interview-prep |
| `applied-llm.md` | Applied LLM / GenAI Engineer | llm-apis, prompt-engineering, structured-output, tool-calling, llm-reliability, llm-cost-latency, text-to-sql |
| `rag.md` | RAG Engineer | embeddings, vector-search, chunking-ingestion, retrieval-quality, rag-pipelines, graph-rag, search-relevance |
| `agents.md` | AI Agents Engineer | agent-architecture, agent-memory, mcp, multi-agent, coding-agents |
| `eval.md` | LLM Evaluation Engineer | eval-design, llm-as-judge, eval-pipelines, online-eval |
| `ai-security.md` | AI Security Engineer | prompt-injection, guardrails, llm-data-privacy, red-teaming |
| `llmops.md` | LLMOps / AI Platform Engineer | llm-observability, llm-gateway, llm-release-management, kubernetes |
| `inference.md` | Inference / Model Serving Engineer | gpu-fundamentals, model-serving, quantization, inference-optimization |
| `fine-tuning.md` | Fine-tuning Engineer | hf-transformers, fine-tuning-data, peft-lora, preference-tuning |
| `ml-engineer.md` | ML Engineer | pytorch, classical-ml, experiment-tracking, ml-pipelines, model-monitoring |
| `data-for-ai.md` | Data Engineer for AI | data-pipelines, document-parsing, data-quality, synthetic-data |
| `multimodal.md` | Multimodal AI Engineer | computer-vision-basics, vision-language-models, image-generation, video-generation, multimodal-retrieval |
| `voice.md` | Voice AI Engineer | audio-basics, speech-to-text, text-to-speech, realtime-voice |
| `ai-product.md` | AI Product Engineer | ai-product-discovery, ai-ux, ai-product-metrics, ai-unit-economics |
| `ai-solutions.md` | AI Solutions Engineer / Architect | requirements-scoping, ai-solution-architecture, enterprise-integration, ai-governance |
| `fullstack-ai.md` | Full-stack AI Engineer | typescript, nextjs, ai-sdk-ui, fullstack-ai-integration |

A direction's targets also name skills owned by other files (for example, the AI Security Engineer targets `tool-calling` and `eval-design`), so progress on one skill counts towards every direction that needs it.

A skill's level (0–4) comes only from evidence, strictly in order:

| Level | Evidence |
| --- | --- |
| 1 | Basic quiz passed (≥ 80%) |
| 2 | All practical tasks done |
| 3 | Project done, with a link to its code |
| 4 | Advanced quiz passed (≥ 80%) and a written explanation of at least 300 characters |

Readiness for a direction is the share of its Middle and Senior target levels covered by current levels.

## Portfolio

[`portfolio/`](portfolio) holds one file per portfolio project, plus `common.md` with the requirements every project shares (README, architecture diagram, Docker Compose, tests, …) and the job search checklist (CV, GitHub profile, mock interviews, applications). A project is complete when every item of its checklist is done and its repository is linked. The format is described in [`portfolio/README.md`](portfolio/README.md); `uv run tracker check-skills` validates it together with the skill tree.

Ready for a Middle position means the Middle targets of the chosen direction are met and 2–3 portfolio projects that fit the direction are complete. Not every project is needed; pick from the ones that fit:

| Direction | Projects that fit |
| --- | --- |
| Applied LLM | `rails-ai-features`, `enterprise-knowledge-assistant`, `ai-copilot-workspace` |
| RAG | `enterprise-knowledge-assistant`, `ai-copilot-workspace` |
| AI Agents | `ai-business-automation-agent`, `ai-copilot-workspace` |
| LLM Evaluation | `enterprise-knowledge-assistant`, `llm-platform-gateway` |
| AI Security | `llm-platform-gateway`, `ai-business-automation-agent` |
| LLMOps / AI Platform | `llm-platform-gateway`, `enterprise-knowledge-assistant` |
| Inference / Model Serving | `document-intelligence-pipeline`, `ai-creative-studio` |
| Fine-tuning | `document-intelligence-pipeline` |
| ML Engineer | `document-intelligence-pipeline` |
| Data Engineer for AI | `document-intelligence-pipeline`, `enterprise-knowledge-assistant` |
| Multimodal | `ai-creative-studio`, `document-intelligence-pipeline` |
| Voice AI | `voice-support-agent` |
| AI Product | `ai-copilot-workspace`, `rails-ai-features` |
| AI Solutions / Architect | `enterprise-knowledge-assistant`, `ai-business-automation-agent` |
| Full-stack AI | `ai-copilot-workspace`, `rails-ai-features` |

## Rules of learning

1. Practice matters more than the number of courses watched; a topic is not done after only watching a course.
2. Every big block ends with a working result, kept in GitHub with code, experiments and a README.
3. Use official documentation as the main source.
4. Do not copy tutorial projects without understanding their architecture.
5. Document the trade-offs of every AI decision.
6. Measure quality, latency and cost instead of judging AI output by feel.
7. Do not build a multi-agent architecture where a simple workflow is enough.
8. Never keep secrets or API keys in Git.
9. Write READMEs and technical documentation in English.
10. Start watching Middle AI Engineer openings once there is something to show.

## Tracker app

A small local web app (FastAPI, Jinja, SQLAlchemy 2.0 async, PostgreSQL) shows the skill tree, the portfolio and a journal of the work done. Progress is measured by evidence (passed quizzes, completed tasks and projects), not by time spent.

### Setup

Requires PostgreSQL and [uv](https://docs.astral.sh/uv/).

```bash
createdb ai_learning_tracker
uv sync
uv run tracker migrate   # apply Alembic migrations
uv run tracker import    # load the skill tree from skills/ and portfolio/
uv run tracker serve     # http://127.0.0.1:8000
```

Configuration:

| Variable | Default |
| --- | --- |
| `DATABASE_URL` | `postgresql+asyncpg://localhost:5432/ai_learning_tracker` (a plain `postgresql://` URL also works) |
| `EXERCISES_DIR` | unset. A local clone of [ai-engineer-exercises](https://github.com/iYasya/ai-engineer-exercises): a skill page links to its level 3 project when `<skill-slug>/l3-project` exists there |
| `EXERCISES_REPO_URL` | `https://github.com/iYasya/ai-engineer-exercises/tree/main` (the base of those links) |
| `TRACKER_HOST`, `TRACKER_PORT` | `127.0.0.1`, `8000` (only `127.0.0.1` and `localhost` are accepted as the request `Host`) |

### Where the data lives

All data is in PostgreSQL. The `skills/` and `portfolio/` Markdown are only the source of the content:

- **Content** (directions, skills, targets, skill tasks, quiz questions, portfolio projects and their checklists) is loaded by `tracker import`.
- **Progress** (skill task state, quiz attempts, skill projects and explanations, portfolio checklist state and repository links, the activity log and journal notes) is written by the app.

After pulling changes, run `uv run tracker migrate && uv run tracker import`.

To change the content, edit the Markdown and run `tracker import` again. The import is idempotent and keeps progress: a skill keeps its quiz results, project and explanation while its slug stays, and a skill task keeps its state while its Ukrainian text stays; a portfolio project keeps its repository link while its slug stays, and a checklist item keeps its state while its Ukrainian text stays. A removed skill or project with progress is reported as a warning. Quiz question, skill task and checklist item ids change on every import, so reload open pages afterwards.

### Pages

- **Dashboard**: levels, streak, this week's activity, portfolio progress, the portfolio projects by status (ready to start, in progress, and the locked ones closest to unlocking with the skills they still miss), the next skills to take up (untouched skills whose prerequisites are at level 2 or higher), the next steps of skills in progress, readiness per direction and the latest activity.
- **Skill tree**: readiness per direction and the graph of every skill, marking the ones that can be learned now and the locked ones; a direction page shows its skills as a graph; a skill page shows the path to level 4 with tasks, project, explanation and quizzes.
- **Portfolio**: each project with its status (locked, unlocked, in progress, complete), the skills it needs with their current and needed level, its requirements, the common requirements and the repository link; the job search checklist.
- **Journal**: statistics (streaks, activity heatmap, last 30 days, quiz results, most active directions), Markdown notes optionally tagged with skills, and the feed of everything done, written automatically.

The interface and the content are available in Ukrainian and English.

### Development

Tests run against a separate database:

```bash
createdb ai_learning_tracker_test   # or set TEST_DATABASE_URL
uv run pytest
uv run ruff check . && uv run ruff format --check .
```

Schema changes: edit `tracker/models.py`, then `uv run alembic revision --autogenerate -m "..."` and review the generated migration.

## How to use the tracker

1. Pick a skill from the dashboard's next skills, or the next step of a skill in progress.
2. Read the description and sources, then pass the basic quiz.
3. Tick tasks only after the work is actually done; build the project and link its code.
4. Pass the advanced quiz and write the explanation of the architecture and trade-offs.
5. Work on the portfolio projects in parallel: a project unlocks when its skills reach the levels its file lists.
6. Write a journal note after a session: what you learned, what was hard, open questions.
