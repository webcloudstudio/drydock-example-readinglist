"""Foundation tests: project tree, application factory, test client, environment check."""

import tomllib
from pathlib import Path

from flask import Flask
from werkzeug.test import Client

from app_server import create_app
from app_server.check_environment import check_environment, require_environment
from app_server.testing import web_client

ROOT = Path(__file__).resolve().parent.parent


# --- Application factory -------------------------------------------------------------


def test_create_app_returns_flask_instance():
    assert isinstance(create_app(), Flask)


def test_create_app_returns_a_new_instance_each_call():
    assert create_app() is not create_app()


def test_create_app_registers_only_the_book_routes():
    # Only the built-in static route, the declared books routes (add, list, remove), and the
    # Reading List page route (GET /) may exist.
    rules = {rule.endpoint for rule in create_app().url_map.iter_rules()}
    assert rules <= {
        "static",
        "books.add_book",
        "books.list_books",
        "books.remove_book",
        "screen.reading_list",
    }


def test_unrouted_path_returns_404_through_test_client(web_client):
    response = web_client.get("/does-not-exist")
    assert response.status_code == 404


# --- Test client helper --------------------------------------------------------------


def test_web_client_returns_werkzeug_test_client():
    assert isinstance(web_client(), Client)


def test_web_client_enables_testing_mode_on_its_app():
    client = web_client()
    assert client.application.config["TESTING"] is True


def test_fixture_client_is_werkzeug_test_client(web_client):
    assert isinstance(web_client, Client)


# --- Project manifest ----------------------------------------------------------------


def _manifest():
    return tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))


def test_pyproject_declares_flask_runtime_dependency():
    dependencies = _manifest()["project"]["dependencies"]
    assert any(dep.lower().startswith("flask") for dep in dependencies)


def test_pyproject_declares_python_311_or_newer():
    assert _manifest()["project"]["requires-python"] == ">=3.11"


def test_pyproject_declares_pytest_and_werkzeug_in_dev_group():
    dev = _manifest()["dependency-groups"]["dev"]
    assert any(dep.lower().startswith("pytest") for dep in dev)
    assert any(dep.lower().startswith("werkzeug") for dep in dev)


def test_uv_lock_file_is_committed_alongside_manifest():
    assert (ROOT / "uv.lock").is_file()


# --- Startup environment check -------------------------------------------------------


def test_check_environment_reports_nothing_for_present_modules():
    assert check_environment(("flask", "werkzeug")) == []


def test_check_environment_reports_missing_module():
    problems = check_environment(("readinglist_no_such_module_xyz",))
    assert len(problems) == 1
    assert "readinglist_no_such_module_xyz" in problems[0]


def test_check_environment_reports_old_python():
    problems = check_environment((), minimum_python=(99, 0))
    assert len(problems) == 1
    assert "99.0" in problems[0]


def test_require_environment_true_when_dependencies_present():
    assert require_environment(("flask",)) is True


def test_require_environment_false_when_dependency_missing():
    assert require_environment(("readinglist_no_such_module_xyz",)) is False
