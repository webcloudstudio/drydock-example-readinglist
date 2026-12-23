# Evidence: Block 1 · Foundational (block-1)

- block type: block
- date: 2026-12-22
- resulting state: closed/verified
- story points (combined assembled cost): 5622
- execution id: 20261223.043608.474Z-2d7f6e58

## Stories built
- Establish the Flask application factory, project layout, and the bin/test.sh runner. (foundation) [story]

## Acceptance tooling authorization
- ARCHITECTURE.md#386ceee5-486e-5d89-8632-4dd7ed7ff9c8: python-package=flask; scope=test; authorization=Drydock test environment
- ARCHITECTURE.md#d67ec094-0304-5971-a9d1-0a510c8a42e4: python-package=flask; scope=test; authorization=Drydock test environment

## Stacked context
- implements: python.md (SP 1735)
- compass: COMPASS.md (SP 871)
- implements: ARCHITECTURE.md (SP 2209)
- stack: flask.md (SP 691)

## Build directory changes
- .gitignore
- app_server/__init__.py
- app_server/check_environment.py
- app_server/testing.py
- bin/test.sh
- pyproject.toml
- tests/test_app_factory.py
- tests/test_runner.py
- tests/test_web_client.py
- uv.lock

## Pre-build acceptance observation
- RED: 386ceee5-486e-5d89-8632-4dd7ed7ff9c8 (ARCHITECTURE.md)
  intent: The application factory returns a Flask application instance.
  error: foundation not built: `app_server` is the package the web-server foundation (django.md, fastapi.md, flask.md) builds, and the build directory has no `app_server/`. The criterion exercises the built application, so it was not run.
- RED: d67ec094-0304-5971-a9d1-0a510c8a42e4 (ARCHITECTURE.md)
  intent: The published client callable returns a test client that answers an unregistered path with 404.
  error: foundation not built: `app_server` is the package the web-server foundation (django.md, fastapi.md, flask.md) builds, and the build directory has no `app_server/`. The criterion exercises the built application, so it was not run.
- RED: cb7a0c25-9af3-59f0-a7d0-96bdd94afb27 (ARCHITECTURE.md)
  intent: The application root provides a POSIX sh test runner that parses without error.
  return code: 1
  stdout:
    sh: 0: cannot open bin/test.sh: No such file
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['sh', '-n', 'bin/test.sh'], returncode=2, stdout='', stderr='sh: 0: cannot open bin/test.sh: No such file\n')
    --- drydock: end values ---
    Traceback (most recent call last):
      File "cb7a0c25-9af3-59f0-a7d0-96bdd94afb27.py", line 6, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 386ceee5-486e-5d89-8632-4dd7ed7ff9c8 (ARCHITECTURE.md)
  intent: The application factory returns a Flask application instance.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: d67ec094-0304-5971-a9d1-0a510c8a42e4 (ARCHITECTURE.md)
  intent: The published client callable returns a test client that answers an unregistered path with 404.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: cb7a0c25-9af3-59f0-a7d0-96bdd94afb27 (ARCHITECTURE.md)
  intent: The application root provides a POSIX sh test runner that parses without error.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
The block is the foundation: app factory, `pyproject.toml` with a committed `uv.lock`, `.venv`, and `bin/test.sh`. Next I'll set up the environment with `uv` and check that the package index is reachable.Dependencies resolved and `uv.lock` was written. Now the package: the startup environment check (copied from the Rigging foundation), the factory, and the test client helper.Now the POSIX runner. It selects `.venv/bin/python` explicitly, never installs anything, and returns pytest's exit status.Now the test suite. It covers the three declared acceptance assertions plus the factory, client, and runner behavior. The runner tests use a temporary copy of `bin/test.sh` so the suite never re-invokes itself.The runner fails because pytest walks up and picks up the parent Drydock `pyproject.toml` (`--maxprocesses` addopts). The application needs its own pytest configuration so it pins its own rootdir.All 13 tests pass through `bin/test.sh`. Next I'll run the three declared acceptance assertions verbatim, check the environment diagnostic under an unrelated interpreter, and run the scoring harness.The two factory assertions failed only because the probe scripts lived in `/tmp`, so `app_server` wasn't on `sys.path`. Rerunning them with the application root on the path:RESULT: SUCCESS

FILES CHANGED:
- pyproject.toml
- uv.lock
- .gitignore
- app_server/__init__.py
- app_server/check_environment.py
- app_server/testing.py
- bin/test.sh
- tests/test_app_factory.py
- tests/test_web_client.py
- tests/test_runner.py

SUMMARY:
- **Factory:** `create_app() -> Flask` in `app_server/__init__.py` returns a new Flask instance with no routes yet. Routes, config, and persistence belong to later blocks.
- **Test client:** `app_server/testing.py` provides `web_client()`, which returns a test client with `TESTING` enabled.
- **Environment check:** `check_environment.py` is copied from Rigging and runs before the Flask import. A missing environment or module stops with the diagnostic. Dependencies are never installed at startup.
- **Dependencies:** `uv venv .venv`, then `uv add flask` and `uv add --dev pytest`. `pyproject.toml` declares Python ≥3.11 and `uv.lock` is committed. I also added `[tool.pytest.ini_options]` with `testpaths = ["tests"]`; without it, pytest picked up the parent Drydock config and failed on `--maxprocesses`.
- **Runner:** `bin/test.sh` is POSIX sh. It runs `.venv/bin/python -m pytest -q` from the application root, exits 1 with an install hint if `.venv` is missing, and otherwise returns pytest's exit status.
- **Tests:** 13 pytest tests, including the three declared acceptance assertions (`arch-create-app`, `arch-web-client`, `arch-runner-syntax`). The runner tests copy `bin/test.sh` into a temp root so the suite never re-invokes itself.
- **Checks run:**
  - `sh bin/test.sh`: 13 passed, exit 0.
  - `sh sources/full_test.sh`: 13 passed, exit 0.
  - `sh -n bin/test.sh`: parses.
  - The three acceptance assertions, run verbatim against the project venv with the app root on `PYTHONPATH`: all pass.
  - Importing `app_server` under an unrelated `/usr/bin/python3` prints the environment diagnostic and exits 1. That interpreter is older than 3.11, so the version check fired; the missing-Flask message was not exercised.
- **Choices to review:**
  - The environment check runs at package import, before Flask is imported, so a bad interpreter stops at import rather than at `create_app()`.
  - `bin/test.sh` calls the venv interpreter directly rather than activating it.
  - I added a `.gitignore` for `.venv/`, `__pycache__/`, `.env`, `data/`, and `.pytest_cache/`.
- Nothing was staged or committed.

BLOCKERS:
- None.

<blueprint-decisions>
[{"spec":"ARCHITECTURE.md","severity":"Low","subject":"Startup environment check placement","decision":"The copied check_environment.py lives at app_server/check_environment.py and runs at package import, before the Flask import, raising SystemExit(1) on failure. The spec says to check before third-party imports but also to keep startup side effects out of imports. I chose the import-time check to satisfy the first requirement. Should the check move into create_app() on replan?"}]
</blueprint-decisions>
