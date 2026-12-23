# Evidence: Block 1 · Foundational (block-1)

- block type: block
- date: 2026-12-22
- resulting state: closed/verified
- story points (combined assembled cost): 5132
- execution id: 20261223.033415.042Z-c7618044

## Stories built
- Establish the Python project tree, uv environment, pytest runner, and Flask application factory. (foundation) [story]

## Acceptance tooling authorization
- ARCHITECTURE.md#b977d8c7-48e3-56a6-9d27-8c8c8bfba881: python-package=flask; scope=runtime; authorization=Commander technology stack
- ARCHITECTURE.md#5029a39f-410f-5177-9a92-225e29135d9f: python-package=werkzeug; scope=test; authorization=Drydock test environment

## Stacked context
- implements: python.md (SP 1735)
- compass: COMPASS.md (SP 816)
- implements: ARCHITECTURE.md (SP 1760)
- stack: flask.md (SP 691)

## Build directory changes
- .gitignore
- app_server/__init__.py
- app_server/check_environment.py
- app_server/testing.py
- bin/test.sh
- pyproject.toml
- tests/conftest.py
- tests/test_foundation.py
- uv.lock

## Pre-build acceptance observation
- RED: b977d8c7-48e3-56a6-9d27-8c8c8bfba881 (ARCHITECTURE.md)
  intent: The application factory returns a Flask application instance.
  error: foundation not built: `app_server` is the package the web-server foundation (django.md, fastapi.md, flask.md) builds, and the build directory has no `app_server/`. The criterion exercises the built application, so it was not run.
- RED: 5029a39f-410f-5177-9a92-225e29135d9f (ARCHITECTURE.md)
  intent: The test client helper returns a client that is an instance of the Werkzeug test client, so requests can be issued in process.
  error: foundation not built: `app_server` is the package the web-server foundation (django.md, fastapi.md, flask.md) builds, and the build directory has no `app_server/`. The criterion exercises the built application, so it was not run.
- RED: 1b0c2efe-985d-50be-a65c-960ce828c3e4 (ARCHITECTURE.md)
  intent: The project dependency manifest declares Flask as a runtime dependency.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      dependencies = []
    --- drydock: end values ---
    Traceback (most recent call last):
      File "1b0c2efe-985d-50be-a65c-960ce828c3e4.py", line 6, in <module>
        assert any(dep.lower().startswith("flask") for dep in dependencies)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: b977d8c7-48e3-56a6-9d27-8c8c8bfba881 (ARCHITECTURE.md)
  intent: The application factory returns a Flask application instance.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5029a39f-410f-5177-9a92-225e29135d9f (ARCHITECTURE.md)
  intent: The test client helper returns a client that is an instance of the Werkzeug test client, so requests can be issued in process.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1b0c2efe-985d-50be-a65c-960ce828c3e4 (ARCHITECTURE.md)
  intent: The project dependency manifest declares Flask as a runtime dependency.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
Empty project with only `pyproject.toml`. I'll set up the environment with uv first, then write the package, runner, and tests.Dependencies resolved through uv. Now the pytest configuration, the package, the environment check copy, the runner, and tests.Now the POSIX runner. It selects `.venv/bin/python` explicitly rather than relying on PATH, and it propagates pytest's exit status.All 16 tests pass through both runners. Next I'll run the declared Architecture acceptance checks verbatim, and confirm the missing-environment failure path.The foundation block is built and the full suite passes: 16 tests, run with `sh bin/test.sh` and with the staged `sh sources/full_test.sh`, both exit 0.

Decisions I made where the spec left room:
- **`bin/test.sh` added in this block.** The block didn't list it, but the Python foundation makes launchers and the test command its responsibility, COMPASS requires `sh bin/test.sh`, and the staged `full_test.sh` dispatches to it. It selects `.venv/bin/python` explicitly and propagates pytest's exit status.
- **Environment check runs at import of `app_server`.** It exits with the diagnostic if Flask or Werkzeug is missing. It is stdlib-only and never installs anything.
- **`.gitignore` added** to keep `.venv/`, caches, and `.env` out of Git.

Other changes:
- **Dependencies, via uv:** Flask is a runtime dependency. pytest and Werkzeug are in the dev group. `uv.lock` is committed. `uv sync --locked` is clean.
- **Application factory:** `app_server/__init__.py` defines `create_app()` returning a Flask app with no routes.
- **Test helper:** `app_server/testing.py` defines `web_client()`, returning a Werkzeug test client with `TESTING` set. `tests/conftest.py` provides the pytest `web_client` fixture on top of it.
- **Environment check:** `app_server/check_environment.py` is a copy of the Rigging file.
- **Tests:** `tests/test_foundation.py` covers the factory, the client, manifest declarations, and the environment check. Each test reads state back and compares it, not stdout.

I ran the three Architecture acceptance checks (`foundation-create-app`, `foundation-web-client`, `foundation-pyproject`) directly, and all pass. A run of `bin/test.sh` with an unrelated PATH also passes, and a run with no `.venv` fails with an install hint and exit 1.

FILES CHANGED:
- pyproject.toml
- uv.lock
- .gitignore
- app_server/__init__.py
- app_server/testing.py
- app_server/check_environment.py
- bin/test.sh
- tests/conftest.py
- tests/test_foundation.py

RESULT: SUCCESS

FILES CHANGED:
- pyproject.toml
- uv.lock
- .gitignore
- app_server/__init__.py
- app_server/testing.py
- app_server/check_environment.py
- bin/test.sh
- tests/conftest.py
- tests/test_foundation.py

SUMMARY:
Established the Python project tree with uv (`pyproject.toml`, committed `uv.lock`, `.venv` created by uv), a pytest runner (`bin/test.sh`, configured via `[tool.pytest.ini_options]`), and the Flask application factory `create_app() -> Flask` with `app_server.testing.web_client()` returning a Werkzeug test client. The startup environment check runs before the Flask import. No routes or persistence were added. Verified: `sh bin/test.sh` → 16 passed, exit 0; `sh sources/full_test.sh` → 16 passed, exit 0; the three declared Architecture acceptance checks pass when run directly. Nothing was committed.

BLOCKERS:
- None.
