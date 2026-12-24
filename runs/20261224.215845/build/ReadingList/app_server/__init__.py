"""ReadingList Flask application package.

The startup environment check runs before Flask is imported so that a missing
dependency produces an actionable diagnostic instead of a bare ImportError.
"""

import sys

from app_server.check_environment import require_environment

if not require_environment(required_modules=("flask",)):
    sys.exit(1)

from flask import Flask  # noqa: E402

from app_server.config import database_dsn  # noqa: E402
from persistence import open_database  # noqa: E402
from app_server.routes import books_blueprint  # noqa: E402

__all__ = ["create_app"]


def create_app() -> Flask:
    """Build the ReadingList Flask application.

    Opens the store once from the configured DSN (no connection is made until first use),
    stores the handle in ``app.extensions["books_db"]``, and registers the book Blueprint.
    """
    app = Flask(__name__)
    app.extensions["books_db"] = open_database(database_dsn())
    app.register_blueprint(books_blueprint)
    return app
