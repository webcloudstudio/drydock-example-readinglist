"""Typed runtime settings for the ReadingList application.

The store location resolves as ``DATABASE_URL``, then ``DATABASE_PATH``, then ``data/app.db``.
Only this module reads those keys. Settings are read when ``create_app()`` runs, never at import.
"""

from __future__ import annotations

import os
from collections.abc import Mapping
from dataclasses import dataclass

__all__ = ["DEFAULT_DATABASE_PATH", "Settings", "load_settings"]

DEFAULT_DATABASE_PATH = "data/app.db"


@dataclass(frozen=True)
class Settings:
    """Resolved runtime settings.

    ``database_dsn`` is passed unchanged to ``persistence.open_database``; the DSN selects the engine.
    """

    database_dsn: str


def load_settings(environ: Mapping[str, str] | None = None) -> Settings:
    """Resolve settings from ``environ`` (defaults to the process environment)."""
    env = os.environ if environ is None else environ
    url = (env.get("DATABASE_URL") or "").strip()
    if url:
        return Settings(database_dsn=url)
    path = (env.get("DATABASE_PATH") or "").strip()
    return Settings(database_dsn=path or DEFAULT_DATABASE_PATH)
