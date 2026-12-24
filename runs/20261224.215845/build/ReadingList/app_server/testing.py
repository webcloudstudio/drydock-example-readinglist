"""Shared test helpers for the ReadingList application."""

from app_server import create_app


def web_client():
    """Return a Flask test client for an application with TESTING enabled."""
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()
