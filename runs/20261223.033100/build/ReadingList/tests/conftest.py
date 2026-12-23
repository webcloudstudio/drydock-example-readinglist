"""Shared pytest fixtures."""

import pytest
from werkzeug.test import Client

from app_server.testing import web_client as make_web_client


@pytest.fixture
def web_client() -> Client:
    """In-process test client delegating to app_server.testing.web_client()."""
    return make_web_client()
