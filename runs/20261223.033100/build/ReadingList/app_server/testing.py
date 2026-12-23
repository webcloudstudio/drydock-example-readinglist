"""Test helpers for the ReadingList application."""

from werkzeug.test import Client

from app_server import create_app


def web_client() -> Client:
    """Return an in-process Werkzeug test client for a fresh application instance."""
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()
