# Evidence: Block 1 · Foundational (block-1)

- block type: block
- date: 2026-12-24
- resulting state: closed/verified
- story points (combined assembled cost): 7979
- execution id: 20261224.220124.164Z-ede5e7df

## Stories built
- Establish the project tree, Python environment, dependency manifest, Flask app factory, and bin/test.sh runner stub. (foundation) [story]

## Acceptance tooling authorization
- ARCHITECTURE.md#84e5ece4-c0c7-54af-b236-a154c81cc304: python-package=flask; scope=runtime; authorization=Commander technology stack

## Stacked context
- implements: python.md (SP 1735)
- compass: COMPASS.md (SP 800)
- implements: ARCHITECTURE.md (SP 1851)
- stack: common.md (SP 2776)
- stack: flask.md (SP 691)

## Build directory changes
- .gitignore
- app_server/__init__.py
- app_server/check_environment.py
- app_server/testing.py
- bin/test.sh
- pyproject.toml
- tests/test_foundation.py
- uv.lock

## Pre-build acceptance observation
- RED: 84e5ece4-c0c7-54af-b236-a154c81cc304 (ARCHITECTURE.md)
  intent: The application factory returns a Flask application instance.
  error: foundation not built: `app_server` is the package the web-server foundation (django.md, fastapi.md, flask.md) builds, and the build directory has no `app_server/`. The criterion exercises the built application, so it was not run.
- RED: 71c185bf-969e-5df2-9c93-c86b8740a05a (ARCHITECTURE.md)
  intent: The shared testing helper returns a client that exposes request methods for the application.
  error: foundation not built: `app_server` is the package the web-server foundation (django.md, fastapi.md, flask.md) builds, and the build directory has no `app_server/`. The criterion exercises the built application, so it was not run.
- RED: 119f0216-6395-5cf5-b730-6bf39d0cd82c (ARCHITECTURE.md)
  intent: The test runner is a valid POSIX sh script at the application root.
  return code: 1
  stdout:
    sh: 0: cannot open bin/test.sh: No such file
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['sh', '-n', 'bin/test.sh'], returncode=2, stdout='', stderr='sh: 0: cannot open bin/test.sh: No such file\n')
    --- drydock: end values ---
    Traceback (most recent call last):
      File "119f0216-6395-5cf5-b730-6bf39d0cd82c.py", line 6, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 84e5ece4-c0c7-54af-b236-a154c81cc304 (ARCHITECTURE.md)
  intent: The application factory returns a Flask application instance.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 71c185bf-969e-5df2-9c93-c86b8740a05a (ARCHITECTURE.md)
  intent: The shared testing helper returns a client that exposes request methods for the application.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 119f0216-6395-5cf5-b730-6bf39d0cd82c (ARCHITECTURE.md)
  intent: The test runner is a valid POSIX sh script at the application root.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by inspecting the build directory and the staged assets.The block is a foundation step. `pyproject.toml` exists with no dependencies yet, and the persistence package (`DATABASE.md`, generated `persistence/`) is not on disk, so I'll keep this block to the three named files plus the environment check and runner. Next I'll set up the environment with `uv`, which resolves `flask` and `pytest` from the registry.Dependencies are locked. Next I'll copy the startup check into the application, then write the app factory, the testing helper, the runner, and the tests.I left a no-op `TYPE_CHECKING` block in that file. Rewriting it cleanly:Now the runner, following the `sh` and `.venv` rules from the spec:Next, the project's own tests. Each one checks a return value, a status code, or an exit status, not captured text.The last test has a pointless single-value parametrize. I'll simplify it, add a `.gitignore` for `.venv/` and caches, then run the acceptance checks and the suite.The runner works in the application, but pytest picked up the parent Drydock `pyproject.toml` (which sets `--maxprocesses=8`) because the application has no pytest config of its own. The fix is to declare the project's pytest settings in its own `pyproject.toml`, so pytest stops searching upward.All 14 tests pass. Now the staged scoring harness, plus the working tree state:Block 1 (foundation) is built. The three named pieces work, and the staged `sources/full_test.sh` passes (14 tests, exit 0).

Acceptance checks, run by hand:
- `arch-create-app-returns-flask`: ok
- `arch-web-client-test-client`: ok
- `arch-test-runner-posix-syntax`: ok

Running the environment check with `/usr/bin/python3` fails with the expected diagnostic.

<blueprint-decisions>
[{"spec":"ARCHITECTURE.md","severity":"Material","subject":"create_app does not open the persistence store yet","decision":"ARCHITECTURE.md says create_app should open the store with open_database(dsn) and store it in app.extensions. The generated persistence package (from DATABASE.md) is not on disk and this block's build instructions do not list it, so I left create_app as a plain Flask factory. Wiring the store belongs with the persistence story. Is that acceptable, or should it change on replan?"}]
</blueprint-decisions>

RESULT: SUCCESS

FILES CHANGED:
- pyproject.toml
- uv.lock
- .gitignore
- app_server/__init__.py
- app_server/check_environment.py
- app_server/testing.py
- bin/test.sh
- tests/test_foundation.py

SUMMARY:
- **Environment:** `.venv` created with `uv venv` (CPython 3.12.13). Dependencies added through `uv`: `flask>=3.1.3` in `[project] dependencies` and `pytest>=9.2.0` in the `dev` group. `uv.lock` is committed-ready, and `uv lock --check` passes.
- **Startup check:** `check_environment.py` copied unchanged from Rigging into `app_server/`. `app_server/__init__.py` runs `require_environment(required_modules=("flask",))` before importing Flask and exits 1 with the diagnostic on failure.
- **App factory:** `create_app() -> Flask` returns a new bare Flask app with no routes, as this block specifies.
- **Test helper:** `app_server/testing.py` defines `web_client()`, which returns a test client with `TESTING` enabled.
- **Runner:** `bin/test.sh` is a POSIX `sh` script. It changes to the application root, uses `.venv/bin/python -m pytest -q`, and exits with pytest's status. It fails with an actionable message if `.venv` is missing.
- **Tests:** `tests/test_foundation.py` has 14 tests covering the factory, the test client's methods and status codes, the environment check, and the runner (syntax and a missing-environment failure). They check return values, status codes, and exit statuses, not output text.
- **pytest config:** I added `[tool.pytest.ini_options] testpaths = ["tests"]` to the application's `pyproject.toml`. Without it, pytest picked up the parent Drydock `pyproject.toml`, whose `--maxprocesses=8` option broke the run.
- **.gitignore:** added for `.venv/`, `__pycache__/`, `.pytest_cache/`, `data/`, and `.env`, following the common stack rules.

Checks run:
- `sh bin/test.sh`: 14 passed, exit 0
- `sh sources/full_test.sh`: 14 passed, exit 0
- Unrelated `/usr/bin/python3`: environment check fails as intended

Not done here, by design:
- `sources/` is unchanged.
- `.venv/` exists in the build directory but is gitignored, so it is not listed as a changed file.
- The store is not opened in `create_app()`. See the blueprint decision above.
