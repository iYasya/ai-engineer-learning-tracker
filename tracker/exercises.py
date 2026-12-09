"""Links from a skill to its exercise in the exercises repository.

The exercises repo groups work as `<skill-slug>/l3-project`. A link is shown only when that
folder exists in a local clone (EXERCISES_DIR), so the app never links to a missing page.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

DEFAULT_REPO_URL = "https://github.com/iYasya/ai-engineer-exercises/tree/main"
PROJECT_FOLDER = "l3-project"


@dataclass(frozen=True)
class Exercises:
    """Without a local clone no links are shown."""

    dir: Path | None = None
    repo_url: str = DEFAULT_REPO_URL

    @classmethod
    def from_env(cls) -> Exercises:
        local = os.environ.get("EXERCISES_DIR")
        return cls(
            dir=Path(local).expanduser() if local else None,
            repo_url=os.environ.get("EXERCISES_REPO_URL") or DEFAULT_REPO_URL,
        )

    def project_url(self, slug: str) -> str | None:
        """The repo URL of the skill's level 3 project, if the clone has that folder."""
        if self.dir is None or not (self.dir / slug / PROJECT_FOLDER).is_dir():
            return None
        return f"{self.repo_url.rstrip('/')}/{slug}/{PROJECT_FOLDER}"
