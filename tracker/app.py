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
from markupsafe import Markup
from pydantic import BaseModel, Field, StringConstraints
from sqlalchemy.ext.asyncio import AsyncSession

from tracker import i18n
from tracker import models as m
from tracker import repository as repo
from tracker import skill_repository as skills
from tracker import tree as tr
from tracker.db import make_engine, make_sessionmaker
from tracker.skills import MAX_QUESTIONS

PACKAGE_DIR = FilePath(__file__).resolve().parent
LANG_COOKIE = "lang"
LOCAL_HOSTS = ["127.0.0.1", "localhost"]
MAX_ID = 2**31 - 1  # the id and number columns are 32-bit integers

# Ids and week numbers outside the column range would make PostgreSQL fail with a 500.
DbId = Annotated[int, Field(ge=1, le=MAX_ID)]
PathId = Annotated[int, Path(ge=1, le=MAX_ID)]

_md = MarkdownIt("commonmark", {"html": False}).enable("table")


def _typography(text: str) -> str:
    """Pandoc-style dashes: --- is an em dash, -- between numbers is an en dash."""
    text = text.replace("---", "—")
    return re.sub(r"(?<=\d)--(?=\d)", "–", text)


def md_inline(text: str) -> Markup:
    return Markup(_md.renderInline(_typography(text)))


def md_block(text: str) -> Markup:
    return Markup(_md.render(text))


def percent(done: float, total: float) -> int:
    return round(100 * done / total) if total else 0


async def get_session(request: Request) -> AsyncIterator[AsyncSession]:
    async with request.app.state.sessionmaker() as session:
        yield session


# Module level, so FastAPI can resolve the annotation under `from __future__ import annotations`.
Session = Annotated[AsyncSession, Depends(get_session)]


class TaskUpdate(BaseModel):
    id: DbId
    done: bool


class StatusUpdate(BaseModel):
    status: str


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


class SettingUpdate(BaseModel):
    key: str
    value: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=80)]


class ReviewUpdate(BaseModel):
    text: str = Field(max_length=50_000)


def create_app(database_url: str | None = None, allowed_hosts: list[str] | None = None) -> FastAPI:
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
    templates.env.filters["hours"] = repo.format_hours
    templates.env.globals["percent"] = percent
    templates.env.globals["STATUSES"] = m.STATUSES
    templates.env.globals["wrap"] = tr.wrap
    templates.env.globals["MIN_EXPLANATION"] = tr.MIN_EXPLANATION
    templates.env.globals["PASS_PERCENT"] = round(100 * tr.PASS_RATIO)
    templates.env.globals["DIRECTION_KEY"] = skills.DIRECTION_KEY

    def lang_of(request: Request) -> str:
        lang = request.cookies.get(LANG_COOKIE, i18n.DEFAULT_LANGUAGE)
        return lang if lang in i18n.LANGUAGES else i18n.DEFAULT_LANGUAGE

    async def render(
        request: Request,
        session: AsyncSession,
        name: str,
        overview: repo.Overview | None = None,
        **context: object,
    ) -> HTMLResponse:
        lang = lang_of(request)
        overview = overview or await repo.load_overview(session)
        return templates.TemplateResponse(
            request,
            name,
            {
                "lang": lang,
                "t": lambda key: i18n.translate(key, lang),
                "tr": lambda value: i18n.pick(value, lang),
                "ov": overview,
                "progress": overview.progress,
                "path": request.url.path,
                **context,
            },
        )

    @app.exception_handler(repo.NotFound)
    async def not_found(_: Request, exc: repo.NotFound) -> JSONResponse:
        return JSONResponse({"detail": str(exc)}, status_code=404)

    @app.exception_handler(repo.InvalidInput)
    async def bad_value(_: Request, exc: repo.InvalidInput) -> JSONResponse:
        return JSONResponse({"detail": str(exc)}, status_code=422)

    # --- pages -------------------------------------------------------------

    @app.get("/", response_class=HTMLResponse)
    async def dashboard(request: Request, session: Session) -> HTMLResponse:
        return await render(
            request, session, "dashboard.html", tree=await skills.load_tree(session)
        )

    @app.get("/tree", response_class=HTMLResponse)
    async def tree_page(request: Request, session: Session) -> HTMLResponse:
        tree = await skills.load_tree(session)
        return await render(request, session, "tree.html", tree=tree, graph=tree.overview_graph())

    @app.get("/tree/{slug}", response_class=HTMLResponse)
    async def direction_page(request: Request, session: Session, slug: str) -> HTMLResponse:
        tree = await skills.load_tree(session)
        direction = tree.direction(slug)
        if direction is None:
            raise HTTPException(status_code=404, detail="direction not found")
        return await render(
            request,
            session,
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
            session,
            "skill.html",
            tree=tree,
            skill=skill,
            evidence=tree.evidence[skill.id],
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
        questions = await skills.load_questions(session, skill, kind)
        # Shuffle questions and options per visit; option values stay the stored index.
        rng = random.Random()
        rng.shuffle(questions)
        orders = {q.id: rng.sample(range(len(q.options)), len(q.options)) for q in questions}
        return await render(
            request,
            session,
            "quiz.html",
            tree=tree,
            skill=skill,
            kind=kind,
            questions=questions,
            orders=orders,
            evidence=tree.evidence[skill.id],
        )

    @app.get("/plan", response_class=HTMLResponse)
    async def plan_page(request: Request, session: Session) -> HTMLResponse:
        return await render(request, session, "plan.html")

    @app.get("/week/{number}", response_class=HTMLResponse)
    async def week_page(request: Request, session: Session, number: int) -> HTMLResponse:
        overview = await repo.load_overview(session)
        week = overview.week(number)
        if week is None:
            raise HTTPException(status_code=404, detail="week not found")
        return await render(
            request,
            session,
            "week.html",
            overview,
            week=week,
            sections=await repo.load_sections(session, week),
            review=await repo.load_review(session, week),
            review_draft=repo.review_draft(
                overview.settings.get(m.SETTING_REVIEW_TEMPLATE, ""), week
            ),
        )

    @app.get("/reference", response_class=HTMLResponse)
    async def reference_page(request: Request, session: Session) -> HTMLResponse:
        return await render(
            request, session, "reference.html", sections=await repo.load_sections(session, None)
        )

    @app.get("/lang/{code}")
    async def set_language(code: str, next: str = "/") -> RedirectResponse:
        target = next if next.startswith("/") and not urlparse(next).netloc else "/"
        response = RedirectResponse(target, status_code=303)
        if code in i18n.LANGUAGES:
            response.set_cookie(LANG_COOKIE, code, max_age=365 * 24 * 3600, samesite="lax")
        return response

    # --- API ---------------------------------------------------------------

    @app.post("/api/task")
    async def api_task(body: TaskUpdate, session: Session) -> dict:
        await repo.set_task(session, body.id, body.done)
        await session.commit()
        overview = await repo.load_overview(session)
        return {"progress": overview.progress}

    @app.post("/api/week/{number}/status")
    async def api_status(number: PathId, body: StatusUpdate, session: Session) -> dict:
        await repo.set_week_status(session, number, body.status)
        await session.commit()
        return {"ok": True}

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

    @app.post("/api/setting")
    async def api_setting(body: SettingUpdate, session: Session) -> dict:
        await repo.set_setting(session, body.key, body.value)
        await session.commit()
        return {"ok": True}

    @app.post("/api/review/{number}")
    async def api_review(number: PathId, body: ReviewUpdate, session: Session) -> dict:
        await repo.save_review(session, number, body.text)
        await session.commit()
        return {"ok": True}

    return app
