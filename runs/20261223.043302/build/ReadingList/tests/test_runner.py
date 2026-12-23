"""Behavior of bin/test.sh, the POSIX sh test runner.

Each runner test copies bin/test.sh into a temporary application root so the
suite never re-invokes itself.
"""

import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

import pytest

APP_ROOT = Path(__file__).resolve().parent.parent
RUNNER = APP_ROOT / "bin" / "test.sh"


def _make_app_root(tmp_path: Path, with_venv: bool) -> Path:
    root = tmp_path / "app"
    (root / "bin").mkdir(parents=True)
    shutil.copy(RUNNER, root / "bin" / "test.sh")
    if with_venv:
        venv_bin = root / ".venv" / "bin"
        venv_bin.mkdir(parents=True)
        # Wrapper that forwards to the interpreter running this test suite.
        wrapper = venv_bin / "python"
        wrapper.write_text(f'#!/bin/sh\nexec "{sys.executable}" "$@"\n')
        wrapper.chmod(wrapper.stat().st_mode | stat.S_IXUSR)
    return root


def _run_runner(root: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["sh", str(root / "bin" / "test.sh")],
        capture_output=True,
        text=True,
        cwd=str(root.parent),
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
    )


def test_runner_parses_as_posix_sh():
    result = subprocess.run(["sh", "-n", str(RUNNER)], capture_output=True, text=True)
    assert result.returncode == 0


def test_runner_exits_nonzero_when_environment_is_missing(tmp_path):
    root = _make_app_root(tmp_path, with_venv=False)
    result = _run_runner(root)
    assert result.returncode != 0


def test_runner_exits_zero_when_every_test_passes(tmp_path):
    root = _make_app_root(tmp_path, with_venv=True)
    (root / "tests").mkdir()
    (root / "tests" / "test_ok.py").write_text("def test_ok():\n    assert True\n")
    result = _run_runner(root)
    assert result.returncode == 0


def test_runner_exits_nonzero_when_a_test_fails(tmp_path):
    root = _make_app_root(tmp_path, with_venv=True)
    (root / "tests").mkdir()
    (root / "tests" / "test_bad.py").write_text("def test_bad():\n    assert False\n")
    result = _run_runner(root)
    assert result.returncode != 0


def test_runner_passes_through_pytest_exit_status(tmp_path):
    root = _make_app_root(tmp_path, with_venv=True)
    (root / "tests").mkdir()
    (root / "tests" / "test_empty_ok.py").write_text("")
    # pytest exits 5 when no tests are collected; the runner must return that status.
    result = _run_runner(root)
    assert result.returncode == 5
