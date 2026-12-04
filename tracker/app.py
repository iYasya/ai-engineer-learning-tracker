"""FastAPI app: server-rendered pages plus a small JSON API for progress updates."""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from datetime import date
from decimal import Decimal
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
from tracker.db import make_engine, make_sessionmaker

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


class CompetencyUpdate(BaseModel):
    id: DbId
    score: int = Field(ge=0, le=m.MAX_SCORE)


class SettingUpdate(BaseModel):
    key: str
    value: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=80)]


class TimeEntryIn(BaseModel):
    day: date
    week: DbId
    # Stored as numeric(6,2): more decimals would be rounded, possibly down to 0.
    hours: Decimal = Field(gt=0, le=24, decimal_places=2)
    category_id: DbId | None = None
    description: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=1, max_length=500)
    ]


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
        return await render(request, session, "dashboard.html")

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
            entries=await repo.load_entries(session, week),
            review=await repo.load_review(session, week),
            review_draft=repo.review_draft(
                overview.settings.get(m.SETTING_REVIEW_TEMPLATE, ""),
                week,
                overview.hours(week),
            ),
            today=date.today(),
        )

    @app.get("/time", response_class=HTMLResponse)
    async def time_page(request: Request, session: Session) -> HTMLResponse:
        overview = await repo.load_overview(session)
        entries = await repo.load_entries(session)
        by_category: dict[int | None, float] = defaultdict(float)
        for entry in entries:
            by_category[entry.category_id] += entry.hours
        total = sum(by_category.values())
        recommended_total = sum(c.recommended_hours for c in overview.categories)
        categories = [
            {
                "name": c.name,
                "hours": by_category.get(c.id, 0.0),
                "actual_share": percent(by_category.get(c.id, 0.0), total),
                "recommended_share": percent(c.recommended_hours, recommended_total),
            }
            for c in overview.categories
        ]
        if by_category.get(None):
            categories.append(
                {
                    "name": None,
                    "hours": by_category[None],
                    "actual_share": percent(by_category[None], total),
                    "recommended_share": 0,
                }
            )
        current = overview.current_week
        return await render(
            request,
            session,
            "time.html",
            overview,
            entries=entries,
            categories=categories,
            today=date.today(),
            default_week=current.number if current else 1,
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

    @app.post("/api/competency")
    async def api_competency(body: CompetencyUpdate, session: Session) -> dict:
        await repo.set_competency(session, body.id, body.score)
        await session.commit()
        return {"ok": True}

    @app.post("/api/setting")
    async def api_setting(body: SettingUpdate, session: Session) -> dict:
        await repo.set_setting(session, body.key, body.value)
        await session.commit()
        return {"ok": True}

    @app.post("/api/time")
    async def api_time_add(body: TimeEntryIn, session: Session) -> dict:
        try:
            await repo.add_entry(
                session,
                day=body.day,
                week_number=body.week,
                hours=float(body.hours),
                category_id=body.category_id,
                description=body.description,
            )
        except repo.NotFound as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
        await session.commit()
        return {"ok": True}

    @app.delete("/api/time/{entry_id}")
    async def api_time_delete(entry_id: PathId, session: Session) -> dict:
        await repo.delete_entry(session, entry_id)
        await session.commit()
        return {"ok": True}

    @app.post("/api/review/{number}")
    async def api_review(number: PathId, body: ReviewUpdate, session: Session) -> dict:
        await repo.save_review(session, number, body.text)
        await session.commit()
        return {"ok": True}

    return app
