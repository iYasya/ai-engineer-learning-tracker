"""Command line: run the server, apply migrations, import the roadmap."""

from __future__ import annotations

import argparse
import asyncio
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_ROADMAP = PROJECT_ROOT / "ai_engineer_16_week_roadmap.md"


def migrate(database_url: str | None = None, configure_logger: bool = True) -> None:
    from alembic import command
    from alembic.config import Config

    config = Config(str(PROJECT_ROOT / "alembic.ini"))
    config.attributes["url"] = database_url
    config.attributes["configure_logger"] = configure_logger
    command.upgrade(config, "head")


async def run_import(path: Path, database_url: str | None = None) -> None:
    from tracker.db import make_engine, make_sessionmaker
    from tracker.importer import import_roadmap

    engine = make_engine(database_url)
    try:
        async with make_sessionmaker(engine)() as session, session.begin():
            summary = await import_roadmap(session, path)
    finally:
        await engine.dispose()
    print(
        f"Imported {summary.stages} stages, {summary.weeks} weeks, {summary.sections} sections, "
        f"{summary.tasks} tasks ({summary.tasks_kept} kept their saved state)."
    )
    for warning in summary.warnings:
        print(f"Warning: {warning}")


def serve(host: str, port: int) -> None:
    import uvicorn

    from tracker.app import create_app

    uvicorn.run(create_app(), host=host, port=port)


def main() -> None:
    parser = argparse.ArgumentParser(prog="tracker", description=__doc__)
    commands = parser.add_subparsers(dest="command")
    run = commands.add_parser("serve", help="run the web app (default)")
    run.add_argument("--host", default=os.environ.get("TRACKER_HOST", "127.0.0.1"))
    run.add_argument("--port", type=int, default=int(os.environ.get("TRACKER_PORT", "8000")))
    commands.add_parser("migrate", help="apply database migrations")
    load = commands.add_parser("import", help="load or refresh the plan from the roadmap file")
    load.add_argument("path", nargs="?", type=Path, default=DEFAULT_ROADMAP)
    args = parser.parse_args()

    if args.command == "migrate":
        migrate()
    elif args.command == "import":
        asyncio.run(run_import(args.path))
    else:
        serve(getattr(args, "host", "127.0.0.1"), getattr(args, "port", 8000))


if __name__ == "__main__":
    main()
