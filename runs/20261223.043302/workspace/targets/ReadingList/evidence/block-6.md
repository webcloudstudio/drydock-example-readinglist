# Evidence: Block 6 · Service (block-6)

- block type: block
- date: 2026-12-22
- resulting state: closed/verified
- story points (combined assembled cost): 4159
- execution id: 20261223.043959.477Z-e3e6b789

## Stories built
- Provide automated tests covering add, ordered list, remove, and empty-field rejection. (automated-tests) [story]

## Acceptance tooling authorization
- FEATURE-AutomatedTests.md#4f5ca1c3-44a7-52b9-9bfb-1507aac604ba: python-package=pytest; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 871)
- implements: FEATURE-AutomatedTests.md (SP 1073)
- context: ARCHITECTURE_compact.md (SP 435)
- context: DATABASE_compact.md (SP 250)

## Build directory changes
- data/app.db-shm
- data/app.db-wal
- tests/test_reading_list_behaviors.py

## Pre-build acceptance observation
- RED: 4f5ca1c3-44a7-52b9-9bfb-1507aac604ba (FEATURE-AutomatedTests.md)
  intent: The automated test module for the reading list behaviors runs to completion with every test passing.
  return code: 1
  stdout:
    no tests ran in 0.00s
  stderr:
    ERROR: file or directory not found: tests/test_reading_list_behaviors.py
    
    
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python', '-m', 'pytest', '-q', 'tests/test_reading_list_behaviors.py'], returncode=4, stdout='\nno tests ran in 0.00s\n', stderr='ERROR: file or directory not found: tests/test_reading_lis… (+20 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "4f5ca1c3-44a7-52b9-9bfb-1507aac604ba.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: b25be108-064d-56bc-a2eb-e672c588e1d0 (FEATURE-AutomatedTests.md)
  intent: The automated test module carries at least one test for each of the four reading list behaviors.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "b25be108-064d-56bc-a2eb-e672c588e1d0.py", line 8, in <module>
        spec.loader.exec_module(module)
      File "<frozen importlib._bootstrap_external>", line 995, in exec_module
      File "<frozen importlib._bootstrap_external>", line 1132, in get_code
      File "<frozen importlib._bootstrap_external>", line 1190, in get_data
    FileNotFoundError: [Errno 2] No such file or directory: '/home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/tests/test_reading_list_behaviors.py'

## Post-build programmatic acceptance
- PASS: 4f5ca1c3-44a7-52b9-9bfb-1507aac604ba (FEATURE-AutomatedTests.md)
  intent: The automated test module for the reading list behaviors runs to completion with every test passing.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    ................                                                         [100%]
    16 passed in 0.51s
- PASS: b25be108-064d-56bc-a2eb-e672c588e1d0 (FEATURE-AutomatedTests.md)
  intent: The automated test module carries at least one test for each of the four reading list behaviors.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    14 test functions collected

## Build summary
I'll start by looking at the build directory and the staged test harness.The listing was cut off at 100 lines. I'll check for `sources/` and read the existing app, test, and fixture files.The app code and the add/remove test files already exist. The spec calls for a new module, `tests/test_reading_list_behaviors.py`. Next I'll read the staged harness, the persistence test fixtures, and the existing list test coverage.I have what I need. The spec names `tests/test_reading_list_behaviors.py` with the `web_client` fixture, and the AC requires at least four `test_` functions. The existing add/remove test files are separate, so I'll add the new module without touching them. Each test tags its own rows, reads state back through the store, and cleans up after itself.Next I'll run the new module, the two declared acceptance checks (with the same commands the spec uses), and the project's full runner.All checks pass. I'll confirm the only change is the new file.RESULT: SUCCESS

FILES CHANGED:
- tests/test_reading_list_behaviors.py

SUMMARY:
I added `tests/test_reading_list_behaviors.py` with 14 test functions (16 cases after parametrization) covering the four behaviors. Each test goes through the `web_client` fixture, which wraps `app_server.testing.web_client()`.
- **Add:** a valid POST answers 303 to `/books`, the stored row matches the submitted title and author, and the book appears on the list page.
- **Ordered list:** three books come back in insertion order from the store, and an earlier-added book appears before a later one on the page.
- **Remove:** DELETE answers 204 and the row is gone on read-back. Removing one book leaves the others in order. An unknown id answers 404 and nothing else changes.
- **Empty-field rejection:** empty and whitespace-only title or author each answer 400, and nothing is stored.

Each test tags its rows with a unique marker and deletes them afterwards, so no test depends on a count or on store-wide ordering. I did not modify `sources/full_test.sh`, and I did not touch the existing add/remove test files.

Checks run, from the application root:
- `.venv/bin/python -m pytest -q tests/test_reading_list_behaviors.py`: 16 passed, exit 0.
- Declared AC `automated-tests-suite` (same pytest command): exit 0.
- Declared AC `automated-tests-coverage` (module-level `test_` count): 14 collected, which meets the minimum of 4, exit 0.
- `sh bin/test.sh` (project runner): 74 passed, exit 0.

I did not run `sources/full_test.sh`, since this story does not declare a full suite.

BLOCKERS:
- None.
