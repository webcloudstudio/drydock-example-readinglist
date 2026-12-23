"""Behavior of the published web_client() test helper."""

from flask.testing import FlaskClient

from app_server.testing import web_client


def test_web_client_returns_flask_test_client():
    client = web_client()
    assert isinstance(client, FlaskClient)


def test_web_client_enables_testing_mode():
    client = web_client()
    assert client.application.config["TESTING"] is True


def test_web_client_answers_unregistered_path_with_404():
    client = web_client()
    response = client.get("/no-such-route-probe")
    assert response.status_code == 404


def test_each_web_client_call_uses_a_fresh_application():
    first = web_client()
    second = web_client()
    assert first.application is not second.application
