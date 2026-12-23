"""Behavior of the Flask application factory."""

from flask import Flask

from app_server import create_app


def test_create_app_returns_flask_instance():
    app = create_app()
    assert isinstance(app, Flask)


def test_create_app_returns_a_new_instance_per_call():
    first = create_app()
    second = create_app()
    assert first is not second


def test_create_app_registers_book_list_and_add_routes():
    app = create_app()
    methods_by_path: dict[str, set[str]] = {}
    for rule in app.url_map.iter_rules():
        if rule.endpoint != "static":
            methods_by_path.setdefault(rule.rule, set()).update(rule.methods or set())
    assert "GET" in methods_by_path["/books"]
    assert "POST" in methods_by_path["/books"]


def test_create_app_resolves_database_dsn_from_settings():
    from app_server.config import load_settings

    app = create_app()
    assert app.config["DATABASE_DSN"] == load_settings().database_dsn


def test_created_app_is_not_in_testing_mode_by_default():
    app = create_app()
    assert app.config["TESTING"] is False
