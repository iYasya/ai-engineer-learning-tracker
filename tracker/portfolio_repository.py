"""Portfolio: import from the portfolio/ folder, queries and progress updates.

The import is idempotent like the skill import: content is replaced, progress is
kept. A project keeps its repository link while its slug stays; a checklist item
keeps its state while an item of the same kind with the same Ukrainian text
stays in the same project (or in the job search list).
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from tracker import journal
from tracker import models as m
from tracker.errors import InvalidInput, NotFound
from tracker.portfolio import Portfolio
from tracker.skill_repository import MAX_URL, valid_url
from tracker.skills import Text

ItemKey = tuple[str, str, str, int]  # project slug ('' for job search), kind, uk text, occurrence


@dataclass
class PortfolioImportSummary:
    projects: int
    items: int
    items_kept: int
    warnings: list[str] = field(default_factory=list)


async def import_portfolio(session: AsyncSession, portfolio: Portfolio) -> PortfolioImportSummary:
    warnings: list[str] = []
    projects = {p.slug: p for p in (await session.scalars(select(m.PortfolioProject))).all()}
    slug_of = {p.id: p.slug for p in projects.values()}

    states: dict[ItemKey, tuple[bool, Any]] = {}
    seen: Counter[tuple[str, str, str]] = Counter()
    for item in (
        await session.scalars(
            select(m.PortfolioItem).order_by(m.PortfolioItem.project_id, m.PortfolioItem.position)
        )
    ).all():
        owner = slug_of.get(item.project_id, "") if item.project_id else ""
        base = (owner, item.kind, item.text["uk"])
        states[(*base, seen[base])] = (item.done, item.done_at)
        seen[base] += 1

    for position, parsed in enumerate(portfolio.projects):
        project = projects.get(parsed.slug)
        if project is None:
            project = projects[parsed.slug] = m.PortfolioProject(slug=parsed.slug)
            session.add(project)
        project.title = parsed.title.as_dict()
        project.description = parsed.description.as_dict()
        project.skills = [{"slug": s.slug, "level": s.level} for s in parsed.skills]
        project.position = position
    wanted = {p.slug for p in portfolio.projects}
    for slug in sorted(set(projects) - wanted):
        removed = projects.pop(slug)
        done = sum(1 for key, (state, _) in states.items() if key[0] == slug and state)
        if removed.repo_url or done:
            warnings.append(f"portfolio project {slug!r} was removed together with its progress")
        await session.delete(removed)
    await session.flush()

    await session.execute(delete(m.PortfolioItem))
    total = kept = 0

    def add(project: m.PortfolioProject | None, kind: str, texts: list[Text]) -> None:
        nonlocal total, kept
        counter: Counter[str] = Counter()
        for index, text in enumerate(texts):
            key = (project.slug if project else "", kind, text.uk, counter[text.uk])
            counter[text.uk] += 1
            done, done_at = states.get(key, (False, None))
            kept += key in states
            total += 1
            session.add(
                m.PortfolioItem(
                    project_id=project.id if project else None,
                    kind=kind,
                    position=index,
                    text=text.as_dict(),
                    done=done,
                    done_at=done_at,
                )
            )

    for parsed in portfolio.projects:
        project = projects[parsed.slug]
        add(project, m.ITEM_REQUIREMENT, parsed.requirements)
        add(project, m.ITEM_COMMON, portfolio.common)
    add(None, m.ITEM_JOB, portfolio.job)
    await session.flush()
    return PortfolioImportSummary(len(portfolio.projects), total, kept, warnings)


# --- queries ------------------------------------------------------------------------

BLOCKED = "blocked"  # a skill is below the level the project needs
UNLOCKED = "unlocked"  # every skill is at its level, work not started
IN_PROGRESS = "in_progress"  # a checklist item is done or the repository is linked
DONE = "done"
STATUSES = (BLOCKED, UNLOCKED, IN_PROGRESS, DONE)


@dataclass
class SkillGap:
    slug: str
    needed: int
    level: int  # current level; 0 for a skill no longer in the tree

    @property
    def met(self) -> bool:
        return self.level >= self.needed


@dataclass
class ProjectView:
    project: m.PortfolioProject
    requirements: list[m.PortfolioItem]
    common: list[m.PortfolioItem]
    skills: list[SkillGap]

    @property
    def skills_met(self) -> int:
        return sum(s.met for s in self.skills)

    @property
    def missing(self) -> list[SkillGap]:
        return [s for s in self.skills if not s.met]

    @property
    def status(self) -> str:
        """Started work counts as in progress even while a skill is still below its level."""
        if self.complete:
            return DONE
        if self.done or self.project.repo_url:
            return IN_PROGRESS
        return BLOCKED if self.missing else UNLOCKED

    @property
    def items(self) -> list[m.PortfolioItem]:
        return self.requirements + self.common

    @property
    def done(self) -> int:
        return sum(i.done for i in self.items)

    @property
    def complete(self) -> bool:
        """Every checklist item is done and the repository is linked."""
        return bool(self.items) and self.done == len(self.items) and bool(self.project.repo_url)


@dataclass
class PortfolioView:
    projects: list[ProjectView]
    job: list[m.PortfolioItem]

    @property
    def items_done(self) -> int:
        return sum(p.done for p in self.projects) + sum(i.done for i in self.job)

    @property
    def items_total(self) -> int:
        return sum(len(p.items) for p in self.projects) + len(self.job)

    @property
    def complete(self) -> int:
        return sum(p.complete for p in self.projects)

    def with_status(self, status: str) -> list[ProjectView]:
        return [p for p in self.projects if p.status == status]

    def closest_blocked(self) -> list[ProjectView]:
        """Blocked projects, fewest missing skills first."""
        return sorted(self.with_status(BLOCKED), key=lambda p: len(p.missing))


async def load_portfolio(session: AsyncSession, levels: dict[str, int]) -> PortfolioView:
    """levels maps a skill slug to its current level."""
    projects = (
        await session.scalars(select(m.PortfolioProject).order_by(m.PortfolioProject.position))
    ).all()
    items = (
        await session.scalars(select(m.PortfolioItem).order_by(m.PortfolioItem.position))
    ).all()
    views = []
    for project in projects:
        own = [i for i in items if i.project_id == project.id]
        views.append(
            ProjectView(
                project,
                [i for i in own if i.kind == m.ITEM_REQUIREMENT],
                [i for i in own if i.kind == m.ITEM_COMMON],
                [SkillGap(s["slug"], s["level"], levels.get(s["slug"], 0)) for s in project.skills],
            )
        )
    return PortfolioView(views, [i for i in items if i.kind == m.ITEM_JOB])


# --- updates ------------------------------------------------------------------------


async def set_item(session: AsyncSession, item_id: int, done: bool) -> m.PortfolioItem:
    item = await session.get(m.PortfolioItem, item_id)
    if item is None:
        raise NotFound(f"checklist item {item_id} does not exist: reload the page")
    if item.done != done:
        item.done = done
        item.done_at = datetime.now(UTC) if done else None
        journal.log(session, m.ACT_PORTFOLIO_ITEM, item.text, project_id=item.project_id, done=done)
    return item


async def set_repo(session: AsyncSession, slug: str, url: str) -> m.PortfolioProject:
    project = await session.scalar(
        select(m.PortfolioProject).where(m.PortfolioProject.slug == slug)
    )
    if project is None:
        raise NotFound(f"portfolio project {slug!r} does not exist")
    url = url.strip()
    if url and (len(url) > MAX_URL or not valid_url(url)):
        raise InvalidInput("the repository link must be an http(s) URL")
    if (url or None) != project.repo_url:
        project.repo_url = url or None
        journal.log(session, m.ACT_PORTFOLIO_REPO, project.title, project_id=project.id, url=url)
    return project
