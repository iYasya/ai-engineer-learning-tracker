from __future__ import annotations

import asyncio
import os
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import text
from sqlalchemy.pool import NullPool

from tracker import models as m
from tracker.app import create_app
from tracker.cli import migrate
from tracker.db import database_url, make_engine, make_sessionmaker
from tracker.exercises import Exercises
from tracker.portfolio import load_portfolio
from tracker.portfolio_repository import import_portfolio
from tracker.skill_importer import import_skills

FIXTURE_SKILLS = Path(__file__).parent / "fixtures" / "skills"
FIXTURE_PORTFOLIO = Path(__file__).parent / "fixtures" / "portfolio.md"

TEST_DATABASE_URL = database_url(
    os.environ.get(
        "TEST_DATABASE_URL", "postgresql+asyncpg://localhost:5432/ai_learning_tracker_test"
    )
)


async def _run(callback: Any) -> Any:
    engine = make_engine(TEST_DATABASE_URL, poolclass=NullPool)
    try:
        async with make_sessionmaker(engine)() as session, session.begin():
            return await callback(session)
    finally:
        await engine.dispose()


def run_in_db(callback: Any) -> Any:
    """Run an async callback(session) in its own transaction and return its result."""
    return asyncio.run(_run(callback))


def sql(query: str, **params: Any) -> list[Any]:
    async def go(session: Any) -> list[Any]:
        result = await session.execute(text(query), params)
        return list(result.all()) if result.returns_rows else []

    return run_in_db(go)


@pytest.fixture(scope="session", autouse=True)
def schema() -> None:
    migrate(TEST_DATABASE_URL, configure_logger=False)


@pytest.fixture
def db() -> str:
    """An empty database with the fixture skill tree and portfolio imported."""
    tables = ", ".join(t.name for t in m.Base.metadata.sorted_tables)

    async def reset(session: Any) -> None:
        await session.execute(text(f"TRUNCATE {tables} RESTART IDENTITY CASCADE"))
        await import_skills(session, FIXTURE_SKILLS)
        await import_portfolio(session, load_portfolio(FIXTURE_PORTFOLIO))

    run_in_db(reset)
    return TEST_DATABASE_URL


@pytest.fixture
def client(db: str) -> Iterator[TestClient]:
    with TestClient(
        create_app(db, exercises=Exercises()), base_url="http://127.0.0.1"
    ) as test_client:
        yield test_client
