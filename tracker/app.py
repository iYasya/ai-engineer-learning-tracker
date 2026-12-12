"""FastAPI app: server-rendered pages plus a small JSON API for progress updates."""

from __future__ import annotations

import random
import re
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path as FilePath
from typing import Annotated
from urllib.parse import urlparse

from fastapi import Depends, FastAPI, HTTPException, Path, Request
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from markdown_it import MarkdownIt
from markupsafe import Markup, escape
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from tracker import i18n
from tracker import journal as jr
from tracker import models as m
from tracker import portfolio_repository as pf
from tracker import skill_repository as skills
from tracker import tree as tr
from tracker.db import make_engine, make_sessionmaker
from tracker.errors import InvalidInput, NotFound
from tracker.exercises import Exercises
from tracker.skills import MAX_QUESTIONS

PACKAGE_DIR = FilePath(__file__).resolve().parent
LANG_COOKIE = "lang"
LOCAL_HOSTS = ["127.0.0.1", "localhost"]
MAX_ID = 2**31 - 1  # the id and number columns are 32-bit integers

# Ids outside the column range would make PostgreSQL fail with a 500.
DbId = Annotated[int, Field(ge=1, le=MAX_ID)]
PathId = Annotated[int, Path(ge=1, le=MAX_ID)]

_md = MarkdownIt("commonmark", {"html": False}).enable("table")


def _typography(text: str) -> str:
    """Pandoc-style dashes: --- is an em dash, -- between numbers is an en dash."""
    text = text.replace("---", "—")
    return re.sub(r"(?<=\d)--(?=\d)", "–", text)


def md_inline(text: str) -> Markup:
    return Markup(_md.renderInline(_typography(text)))


# Skill cost notes start with "(Paid API" / "(Платний API"; the hint says a local model often works.
_PAID_API = re.compile(r"\((Paid API|Платний API)\b")


def paid_hint(html: Markup, hint: str) -> Markup:
    title = escape(hint)
    return Markup(_PAID_API.sub(rf'(<abbr class="paid-hint" title="{title}">\1</abbr>', str(html)))


def md_block(text: str) -> Markup:
    return Markup(_md.render(text))


def percent(done: float, total: float) -> int:
    return round(100 * done / total) if total else 0


def _stats(
    tree: skills.TreeView, entries: list[m.Activity], notes: list[m.JournalNote]
) -> jr.Stats:
    owner_of = {s.id: tree.owner(s) for s in tree.skills}
    return jr.build_stats(
        entries, [jr.local_day(n.created_at) for n in notes], owner_of, jr.today()
    )


async def _load_portfolio(session: AsyncSession, tree: skills.TreeView) -> pf.PortfolioView:
    return await pf.load_portfolio(session, {s.slug: tree.level(s) for s in tree.skills})


def _portfolio_progress(view: pf.PortfolioView) -> dict[str, tuple[int, int]]:
    progress = {"portfolio": (view.items_done, view.items_total)}
    for p in view.projects:
        progress[f"project-{p.project.slug}"] = (p.done, len(p.items))
    progress["job"] = (sum(i.done for i in view.job), len(view.job))
    return progress


async def get_session(request: Request) -> AsyncIterator[AsyncSession]:
    async with request.app.state.sessionmaker() as session:
        yield session


# Module level, so FastAPI can resolve the annotation under `from __future__ import annotations`.
Session = Annotated[AsyncSession, Depends(get_session)]


class SkillTaskUpdate(BaseModel):
    id: DbId
    done: bool


class QuizAnswers(BaseModel):
    # question id -> index of the chosen option
    answers: dict[DbId, Annotated[int, Field(ge=0, le=9)]] = Field(max_length=MAX_QUESTIONS)


class ProjectUpdate(BaseModel):
    url: str = Field(default="", max_length=skills.MAX_URL)
    done: bool


class ExplanationUpdate(BaseModel):
    text: str = Field(max_length=skills.MAX_EXPLANATION)


class ItemUpdate(BaseModel):
    id: DbId
    done: bool


class RepoUpdate(BaseModel):
    url: str = Field(default="", max_length=skills.MAX_URL)


class MainDirectionUpdate(BaseModel):
    slug: str = Field(max_length=80)


class NoteBody(BaseModel):
    text: str = Field(max_length=jr.MAX_NOTE)
    skills: list[Annotated[str, Field(max_length=80)]] = Field(default=[], max_length=100)


def create_app(
    database_url: str | None = None,
    allowed_hosts: list[str] | None = None,
    exercises: Exercises | None = None,
) -> FastAPI:
    exercises = exercises or Exercises.from_env()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        engine = make_engine(database_url)
        app.state.sessionmaker = make_sessionmaker(engine)
        yield
        await engine.dispose()

    app = FastAPI(
        title="AI Engineer Learning Tracker", docs_url=None, redoc_url=None, lifespan=lifespan
    )
    # Local-only app without auth: reject foreign Host headers (DNS rebinding).
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=allowed_hosts or LOCAL_HOSTS)
    app.mount("/static", StaticFiles(directory=PACKAGE_DIR / "static"), name="static")
    templates = Jinja2Templates(directory=PACKAGE_DIR / "templates")
    templates.env.filters["md"] = md_block
    templates.env.filters["inline"] = md_inline
    templates.env.filters["paid_hint"] = paid_hint
    templates.env.globals["percent"] = percent
    templates.env.globals["wrap"] = tr.wrap
    templates.env.globals["MIN_EXPLANATION"] = tr.MIN_EXPLANATION
    templates.env.globals["PASS_PERCENT"] = round(100 * tr.PASS_RATIO)
    templates.env.globals["AVAILABLE_FROM"] = tr.AVAILABLE_FROM

    def lang_of(request: Request) -> str:
        lang = request.cookies.get(LANG_COOKIE, i18n.DEFAULT_LANGUAGE)
        return lang if lang in i18n.LANGUAGES else i18n.DEFAULT_LANGUAGE

    async def render(request: Request, name: str, **context: object) -> HTMLResponse:
        lang = lang_of(request)
        return templates.TemplateResponse(
            request,
            name,
            {
                "lang": lang,
                "t": lambda key: i18n.translate(key, lang),
                "tr": lambda value: i18n.pick(value, lang),
                "path": request.url.path,
                **context,
            },
        )

    @app.exception_handler(NotFound)
    async def not_found(_: Request, exc: NotFound) -> JSONResponse:
        return JSONResponse({"detail": str(exc)}, status_code=404)

    @app.exception_handler(InvalidInput)
    async def bad_value(_: Request, exc: InvalidInput) -> JSONResponse:
        return JSONResponse({"detail": str(exc)}, status_code=422)

    # --- pages -------------------------------------------------------------

    @app.get("/", response_class=HTMLResponse)
    async def dashboard(request: Request, session: Session) -> HTMLResponse:
        tree = await skills.load_tree(session)
        entries = await jr.load_activity(session)
        notes = await jr.load_notes(session)
        return await render(
            request,
            "dashboard.html",
            tree=tree,
            portfolio=await _load_portfolio(session, tree),
            stats=_stats(tree, entries, notes),
            feed=jr.feed(entries, notes, limit=5),
        )

    @app.get("/tree", response_class=HTMLResponse)
    async def tree_page(request: Request, session: Session) -> HTMLResponse:
        tree = await skills.load_tree(session)
        return await render(request, "tree.html", tree=tree, graph=tree.overview_graph())

    @app.get("/tree/{slug}", response_class=HTMLResponse)
    async def direction_page(request: Request, session: Session, slug: str) -> HTMLResponse:
        tree = await skills.load_tree(session)
        direction = tree.direction(slug)
        if direction is None:
            raise HTTPException(status_code=404, detail="direction not found")
        return await render(
            request,
            "direction.html",
            tree=tree,
            direction=direction,
            graph=tree.direction_graph(direction),
            targets=tree.targets_by_slug(direction),
        )

    @app.get("/skill/{slug}", response_class=HTMLResponse)
    async def skill_page(request: Request, session: Session, slug: str) -> HTMLResponse:
        tree = await skills.load_tree(session)
        skill = tree.by_slug.get(slug)
        if skill is None:
            raise HTTPException(status_code=404, detail="skill not found")
        return await render(
            request,
            "skill.html",
            tree=tree,
            skill=skill,
            evidence=tree.evidence[skill.id],
            exercise_url=exercises.project_url(skill.slug),
            tasks=await skills.load_skill_tasks(session, skill),
            attempts=await skills.load_attempts(session, skill),
            owner=next(d for d in tree.directions if d.id == skill.direction_id),
        )

    @app.get("/skill/{slug}/quiz/{kind}", response_class=HTMLResponse)
    async def quiz_page(request: Request, session: Session, slug: str, kind: str) -> HTMLResponse:
        tree = await skills.load_tree(session)
        skill = tree.by_slug.get(slug)
        if skill is None or kind not in m.QUIZ_KINDS:
            raise HTTPException(status_code=404, detail="quiz not found")
        pool = await skills.load_questions(session, skill, kind)
        # A random sample of the pool in random order, options shuffled; option values stay
        # the stored index.
        rng = random.Random()
        questions = rng.sample(pool, skills.quiz_size(kind, len(pool)))
        orders = {q.id: rng.sample(range(len(q.options)), len(q.options)) for q in questions}
        return await render(
            request,
            "quiz.html",
            tree=tree,
            skill=skill,
            kind=kind,
            questions=questions,
            pool=len(pool),
            orders=orders,
            evidence=tree.evidence[skill.id],
        )

    @app.get("/portfolio", response_class=HTMLResponse)
    async def portfolio_page(request: Request, session: Session) -> HTMLResponse:
        tree = await skills.load_tree(session)
        return await render(
            request,
            "portfolio.html",
            tree=tree,
            portfolio=await _load_portfolio(session, tree),
        )

    @app.get("/journal", response_class=HTMLResponse)
    async def journal_page(request: Request, session: Session) -> HTMLResponse:
        tree = await skills.load_tree(session)
        entries = await jr.load_activity(session)
        notes = await jr.load_notes(session)
        return await render(
            request,
            "journal.html",
            tree=tree,
            stats=_stats(tree, entries, notes),
            feed=jr.feed(entries, notes),
        )

    @app.get("/lang/{code}")
    async def set_language(code: str, next: str = "/") -> RedirectResponse:
        target = next if next.startswith("/") and not urlparse(next).netloc else "/"
        response = RedirectResponse(target, status_code=303)
        if code in i18n.LANGUAGES:
            response.set_cookie(LANG_COOKIE, code, max_age=365 * 24 * 3600, samesite="lax")
        return response

    # --- API ---------------------------------------------------------------

    async def skill_state(session: AsyncSession, skill: m.Skill) -> dict:
        tree = await skills.load_tree(session)
        evidence = tree.evidence[skill.id]
        return {
            "level": evidence.level,
            "tasks": [evidence.tasks_done, evidence.tasks_total],
            "steps": {step: evidence.step_done(step) for step in tr.STEPS},
        }

    @app.post("/api/skill-task")
    async def api_skill_task(body: SkillTaskUpdate, session: Session) -> dict:
        skill = await skills.set_skill_task(session, body.id, body.done)
        await session.commit()
        return await skill_state(session, skill)

    @app.post("/api/skill/{slug}/quiz/{kind}")
    async def api_quiz(
        request: Request, slug: str, kind: str, body: QuizAnswers, session: Session
    ) -> dict:
        result = await skills.grade_quiz(session, slug, kind, body.answers)
        await session.commit()
        skill = await skills.skill_by_slug(session, slug)
        lang = lang_of(request)
        answers = [
            {**answer, "why": md_inline(i18n.pick(answer["why"], lang)) or None}
            for answer in result.answers
        ]
        return {
            "correct": result.correct,
            "total": result.total,
            "passed": result.passed,
            "answers": answers,
            **await skill_state(session, skill),
        }

    @app.post("/api/skill/{slug}/project")
    async def api_project(slug: str, body: ProjectUpdate, session: Session) -> dict:
        skill = await skills.set_project(session, slug, body.url, body.done)
        await session.commit()
        return await skill_state(session, skill)

    @app.post("/api/skill/{slug}/explanation")
    async def api_explanation(slug: str, body: ExplanationUpdate, session: Session) -> dict:
        skill = await skills.save_explanation(session, slug, body.text)
        await session.commit()
        return await skill_state(session, skill)

    @app.post("/api/main-direction")
    async def api_main_direction(body: MainDirectionUpdate, session: Session) -> dict:
        await skills.set_main_direction(session, body.slug)
        await session.commit()
        return {"ok": True}

    @app.post("/api/portfolio-item")
    async def api_portfolio_item(body: ItemUpdate, session: Session) -> dict:
        await pf.set_item(session, body.id, body.done)
        await session.commit()
        view = await _load_portfolio(session, await skills.load_tree(session))
        return {
            "progress": _portfolio_progress(view),
            "statuses": {p.project.slug: p.status for p in view.projects},
        }

    @app.post("/api/portfolio/{slug}/repo")
    async def api_portfolio_repo(slug: str, body: RepoUpdate, session: Session) -> dict:
        await pf.set_repo(session, slug, body.url)
        await session.commit()
        return {"ok": True}

    @app.post("/api/journal")
    async def api_add_note(body: NoteBody, session: Session) -> dict:
        note = await jr.add_note(session, body.text, body.skills)
        await session.commit()
        return {"id": note.id}

    @app.post("/api/journal/{note_id}")
    async def api_update_note(note_id: PathId, body: NoteBody, session: Session) -> dict:
        await jr.update_note(session, note_id, body.text, body.skills)
        await session.commit()
        return {"ok": True}

    @app.delete("/api/journal/{note_id}")
    async def api_delete_note(note_id: PathId, session: Session) -> dict:
        await jr.delete_note(session, note_id)
        await session.commit()
        return {"ok": True}

    return app
