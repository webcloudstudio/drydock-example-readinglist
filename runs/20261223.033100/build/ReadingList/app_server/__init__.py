"""ReadingList Flask application package.

The startup environment check runs before any third-party import so that a missing
virtual environment fails with an actionable diagnostic instead of a bare ImportError.
It never installs dependencies.
"""

from app_server.check_environment import require_environment

if not require_environment(("flask", "werkzeug")):
    raise SystemExit(1)

from flask import Flask  # noqa: E402


def create_app() -> Flask:
    """Return a configured Flask application with the book and page routes registered."""
    from app_server.books import books_bp
    from app_server.screen import screen_bp

    app = Flask(__name__)
    app.register_blueprint(books_bp)
    app.register_blueprint(screen_bp)
    return app
