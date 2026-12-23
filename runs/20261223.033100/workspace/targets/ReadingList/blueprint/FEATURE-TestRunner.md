---
drydock_blueprint_id: eab54bef-f288-4ebe-81ea-fb65c72ae2fb
drydock_core_id: eab54bef-f288-4ebe-81ea-fb65c72ae2fb
---
# FEATURE: Test Runner

| Field       | Value |
|-------------|-------|
| Version     | 20261222 V1 |
| Description | POSIX `bin/test.sh` runner that executes the complete automated test suite and exits zero only when every test passes. |
| Depends On  | DATABASE.md, FEATURE-AddBook.md, FEATURE-BookValidation.md, FEATURE-ListBooks.md, FEATURE-RemoveBook.md, SCREEN-ReadingList.md, FEATURE-TestCoverage.md |
| Provides    | `sh bin/test.sh` |
| Phase       | 1 |

## Purpose

The application provides `bin/test.sh` at the application root, a POSIX `sh` script that runs the complete automated test suite and exits with the suite's exit status. `sh bin/test.sh` exits zero only when every automated test passes.

## Behavior

- The script selects the `.venv/bin/python` interpreter and runs `pytest -q` from the application root.
- The script exits with the exit status of that pytest run.
- The script does not filter, skip, or reinterpret any test.

## Database Interface

- None — persistence is owned by FEATURE-AddBook.md, FEATURE-ListBooks.md, and FEATURE-RemoveBook.md.

## Programmatic Acceptance

=== AC test-runner-posix-syntax ===
Intent: The runner script is valid POSIX sh syntax, so it runs under a POSIX shell.

import subprocess

result = subprocess.run(["sh", "-n", "bin/test.sh"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC test-runner-posix-syntax ===

=== AC test-runner-full-suite ===
Intent: Running the complete suite through the scoring entry point exits zero only when every automated test passes.
Suite: full

import subprocess

result = subprocess.run(["sh", "sources/full_test.sh"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC test-runner-full-suite ===

## User Acceptance

- None.

## Guardrails

- `bin/test.sh` never filters, skips, or reinterprets the complete test suite.
- `bin/test.sh` never reports success when any automated test fails.
- The runner is a POSIX `sh` script and does not depend on bash-only syntax.
