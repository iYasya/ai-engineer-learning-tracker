"""Command line: run the server, apply migrations, import the roadmap and the skill tree."""

from __future__ import annotations

import argparse
import asyncio
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_ROADMAP = PROJECT_ROOT / "ai_engineer_16_week_roadmap.md"
DEFAULT_SKILLS = PROJECT_ROOT / "skills"


def check_skills(path: Path) -> None:
    from tracker.skills import SkillFileError, load_tree

    try:
        tree = load_tree(path)
    except SkillFileError as error:
        raise SystemExit(f"Invalid skill tree: {error}") from None
    questions = sum(len(q) for s in tree.skills.values() for q in s.quizzes.values())
    print(
        f"OK: {len(tree.directions)} directions, {len(tree.skills)} skills, "
        f"{questions} quiz questions."
    )


def migrate(database_url: str | None = None, configure_logger: bool = True) -> None:
    from alembic import command
    from alembic.config import Config

    config = Config(str(PROJECT_ROOT / "alembic.ini"))
    config.attributes["url"] = database_url
    config.attributes["configure_logger"] = configure_logger
    command.upgrade(config, "head")


async def run_import(path: Path, skills: Path, database_url: str | None = None) -> None:
    from tracker.db import make_engine, make_sessionmaker
    from tracker.importer import import_roadmap
    from tracker.skill_importer import import_skills
    from tracker.skills import SkillFileError

    engine = make_engine(database_url)
    try:
        async with make_sessionmaker(engine)() as session, session.begin():
            summary = await import_roadmap(session, path)
            tree = await import_skills(session, skills)
    except SkillFileError as error:
        raise SystemExit(f"Invalid skill tree: {error}") from None
    finally:
        await engine.dispose()
    print(
        f"Imported {summary.stages} stages, {summary.weeks} weeks, {summary.sections} sections, "
        f"{summary.tasks} tasks ({summary.tasks_kept} kept their saved state)."
    )
    print(
        f"Imported {tree.directions} directions, {tree.skills} skills, {tree.tasks} skill tasks "
        f"({tree.tasks_kept} kept their saved state), {tree.questions} quiz questions."
    )
    for warning in [*summary.warnings, *tree.warnings]:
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
    check = commands.add_parser("check-skills", help="validate the skill tree files")
    check.add_argument("path", nargs="?", type=Path, default=DEFAULT_SKILLS)
    load = commands.add_parser("import", help="load or refresh the plan and the skill tree")
    load.add_argument("path", nargs="?", type=Path, default=DEFAULT_ROADMAP)
    load.add_argument("--skills", type=Path, default=DEFAULT_SKILLS, help="skill tree folder")
    args = parser.parse_args()

    if args.command == "migrate":
        migrate()
    elif args.command == "check-skills":
        check_skills(args.path)
    elif args.command == "import":
        asyncio.run(run_import(args.path, args.skills))
    else:
        serve(getattr(args, "host", "127.0.0.1"), getattr(args, "port", 8000))


if __name__ == "__main__":
    main()
