"""ReadingList Flask application package.

The startup environment check runs before any third-party import, so a missing
dependency stops with an actionable diagnostic instead of a bare ImportError.
Dependencies are never installed here.
"""

import sys

from app_server.check_environment import require_environment

if not require_environment(required_modules=("flask",)):
    raise SystemExit(1)

from flask import Flask  # noqa: E402

from app_server.config import load_settings  # noqa: E402
from app_server.routes import books_blueprint  # noqa: E402


def create_app() -> Flask:
    """Build and return the ReadingList Flask application.

    Resolves the store DSN from settings and registers the book routes. The store is not
    opened or initialized here; each request opens its own connection.
    """
    settings = load_settings()
    app = Flask(__name__)
    app.config["DATABASE_DSN"] = settings.database_dsn
    app.register_blueprint(books_blueprint)
    return app


__all__ = ["create_app"]
