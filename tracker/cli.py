"""Command line: run the server, apply migrations, import the skill tree and the portfolio."""

from __future__ import annotations

import argparse
import asyncio
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SKILLS = PROJECT_ROOT / "skills"
DEFAULT_PORTFOLIO = PROJECT_ROOT / "portfolio"


def check_content(skills: Path, portfolio: Path) -> None:
    from tracker.portfolio import load_portfolio
    from tracker.skills import SkillFileError, load_tree

    try:
        tree = load_tree(skills)
        # Only the import needs the portfolio; the skill files can be checked without it.
        projects = load_portfolio(portfolio, tree.skills).projects if portfolio.exists() else []
    except SkillFileError as error:
        raise SystemExit(f"Invalid content: {error}") from None
    if not portfolio.exists():
        print(f"Note: {portfolio} does not exist, only the skill tree was checked.")
    questions = sum(len(q) for s in tree.skills.values() for q in s.quizzes.values())
    print(
        f"OK: {len(tree.directions)} directions, {len(tree.skills)} skills, "
        f"{questions} quiz questions, {len(projects)} portfolio projects."
    )


def migrate(database_url: str | None = None, configure_logger: bool = True) -> None:
    from alembic import command
    from alembic.config import Config

    config = Config(str(PROJECT_ROOT / "alembic.ini"))
    config.attributes["url"] = database_url
    config.attributes["configure_logger"] = configure_logger
    command.upgrade(config, "head")


async def run_import(skills: Path, portfolio: Path, database_url: str | None = None) -> None:
    from tracker.db import make_engine, make_sessionmaker
    from tracker.portfolio import load_portfolio
    from tracker.portfolio_repository import import_portfolio
    from tracker.skill_importer import import_tree
    from tracker.skills import SkillFileError, load_tree

    try:
        tree = load_tree(skills)
        parsed = load_portfolio(portfolio, tree.skills)
    except SkillFileError as error:
        raise SystemExit(f"Invalid content: {error}") from None
    engine = make_engine(database_url)
    try:
        async with make_sessionmaker(engine)() as session, session.begin():
            summary = await import_tree(session, tree)
            projects = await import_portfolio(session, parsed)
    finally:
        await engine.dispose()
    print(
        f"Imported {summary.directions} directions, {summary.skills} skills, "
        f"{summary.tasks} skill tasks ({summary.tasks_kept} kept their saved state), "
        f"{summary.questions} quiz questions."
    )
    print(
        f"Imported {projects.projects} portfolio projects, {projects.items} checklist items "
        f"({projects.items_kept} kept their saved state)."
    )
    for warning in [*summary.warnings, *projects.warnings]:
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
    check = commands.add_parser(
        "check-skills", help="validate the skill tree files and the portfolio"
    )
    load = commands.add_parser("import", help="load or refresh the skill tree and the portfolio")
    for sub in (check, load):
        sub.add_argument("--skills", type=Path, default=DEFAULT_SKILLS, help="skill tree folder")
        sub.add_argument(
            "--portfolio", type=Path, default=DEFAULT_PORTFOLIO, help="portfolio folder"
        )
    args = parser.parse_args()

    if args.command == "migrate":
        migrate()
    elif args.command == "check-skills":
        check_content(args.skills, args.portfolio)
    elif args.command == "import":
        asyncio.run(run_import(args.skills, args.portfolio))
    else:
        serve(getattr(args, "host", "127.0.0.1"), getattr(args, "port", 8000))


if __name__ == "__main__":
    main()
