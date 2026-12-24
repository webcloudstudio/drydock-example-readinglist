"""Runtime configuration for the ReadingList application.

The store DSN is resolved from ``DATABASE_URL``, then ``DATABASE_PATH``, then the
default ``data/app.db``. Nothing else is configured here yet.
"""

from __future__ import annotations

import os
from collections.abc import Mapping

DEFAULT_DATABASE_PATH = "data/app.db"

__all__ = ["DEFAULT_DATABASE_PATH", "database_dsn"]


def database_dsn(environ: Mapping[str, str] | None = None) -> str:
    """Return the store DSN selected by the environment, falling back to the default path."""
    env = os.environ if environ is None else environ
    return env.get("DATABASE_URL") or env.get("DATABASE_PATH") or DEFAULT_DATABASE_PATH
