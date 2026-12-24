"""Foundation behavior: application factory, test client, environment check, runner."""

import shutil
import subprocess
from pathlib import Path

from flask import Flask

from app_server import create_app
from app_server.check_environment import check_environment, require_environment
from app_server.testing import web_client

APP_ROOT = Path(__file__).resolve().parent.parent


# --- create_app ---------------------------------------------------------------


def test_create_app_returns_flask_instance():
    assert isinstance(create_app(), Flask)


def test_create_app_returns_a_new_application_each_call():
    first = create_app()
    second = create_app()
    assert first is not second


def test_create_app_registers_only_the_book_routes():
    paths = sorted({rule.rule for rule in create_app().url_map.iter_rules()})
    assert paths == ["/books", "/books/<book_id>", "/static/<path:filename>"]


# --- web_client ---------------------------------------------------------------


def test_web_client_exposes_request_methods():
    client = web_client()
    for method in ("get", "post", "delete"):
        assert callable(getattr(client, method, None))


def test_web_client_application_has_testing_enabled():
    client = web_client()
    assert client.application.config["TESTING"] is True


def test_web_client_unknown_route_returns_404():
    response = web_client().get("/no-such-route")
    assert response.status_code == 404


# --- startup environment check -----------------------------------------------


def test_check_environment_reports_no_problem_for_present_module():
    assert check_environment(required_modules=("json",)) == []


def test_check_environment_reports_missing_module_by_name():
    problems = check_environment(required_modules=("no_such_module_readinglist",))
    assert len(problems) == 1
    assert "no_such_module_readinglist" in problems[0]


def test_require_environment_returns_false_for_missing_module():
    assert require_environment(required_modules=("no_such_module_readinglist",)) is False


def test_require_environment_returns_true_when_satisfied():
    assert require_environment(required_modules=("json",)) is True


def test_check_environment_reports_old_python_version():
    problems = check_environment(required_modules=(), minimum_python=(99, 0))
    assert len(problems) == 1


# --- bin/test.sh runner -------------------------------------------------------


def test_runner_is_valid_posix_sh_syntax():
    result = subprocess.run(
        ["sh", "-n", str(APP_ROOT / "bin" / "test.sh")],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0


def test_runner_exits_nonzero_when_environment_missing(tmp_path):
    # A copy of the runner in a tree without .venv must fail rather than pass.
    (tmp_path / "bin").mkdir()
    runner = tmp_path / "bin" / "test.sh"
    shutil.copy(APP_ROOT / "bin" / "test.sh", runner)
    result = subprocess.run(["sh", str(runner)], capture_output=True, text=True)
    assert result.returncode != 0


def test_runner_is_present_at_application_root():
    assert (APP_ROOT / "bin" / "test.sh").is_file()
