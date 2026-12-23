---
drydock_blueprint_id: d682fbc2-6327-4e26-ad9c-93c5b10e8f9f
drydock_core_id: d682fbc2-6327-4e26-ad9c-93c5b10e8f9f
---
# FEATURE: Test Coverage

| Field       | Value |
|-------------|-------|
| Version     | 20261222 V1 |
| Description | Automated pytest suite covering adding, listing in order, removing, and rejecting empty fields. |
| Depends On  | FEATURE-AddBook.md, FEATURE-ListBooks.md, FEATURE-RemoveBook.md, FEATURE-BookValidation.md, SCREEN-ReadingList.md |
| Provides    | — |
| Phase       | 1 |

## Purpose

The application carries automated tests for each behavior: adding a book, listing books in the order added, removing a book, and rejecting an empty title or author. The suite runs with `pytest -q` from the application root.

## Test Structure

- Tests live under the application's `tests/` directory.
- Each behavior has at least one test that exercises its route or function through the application.
- Tests create the state they need, do not depend on one another, and do not depend on ordering.
- Tests assert declared status codes and returned state, never printed text.

## Database Interface

- None — persistence is owned by FEATURE-AddBook.md, FEATURE-ListBooks.md, and FEATURE-RemoveBook.md.

## Programmatic Acceptance

=== AC test-coverage-suite-passes ===
Intent: The application's complete pytest suite runs from the application root and every test in it passes.

import subprocess
import sys

import app_server

result = subprocess.run([sys.executable, "-m", "pytest", "-q"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC test-coverage-suite-passes ===

=== AC test-coverage-add ===
Intent: At least one test selects and passes for adding a book.

import subprocess
import sys

import app_server

result = subprocess.run(
    [sys.executable, "-m", "pytest", "-q", "-k", "add or create"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC test-coverage-add ===

=== AC test-coverage-list-order ===
Intent: At least one test selects and passes for listing books in the order they were added.

import subprocess
import sys

import app_server

result = subprocess.run(
    [sys.executable, "-m", "pytest", "-q", "-k", "list or order"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC test-coverage-list-order ===

=== AC test-coverage-remove ===
Intent: At least one test selects and passes for removing a book.

import subprocess
import sys

import app_server

result = subprocess.run(
    [sys.executable, "-m", "pytest", "-q", "-k", "remove or delete"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC test-coverage-remove ===

=== AC test-coverage-reject-empty ===
Intent: At least one test selects and passes for rejecting an empty title or author.

import subprocess
import sys

import app_server

result = subprocess.run(
    [sys.executable, "-m", "pytest", "-q", "-k", "empty or reject"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC test-coverage-reject-empty ===

## User Acceptance

- None.

## Guardrails

- The suite never filters, skips, or reinterprets a test to make the run pass.
- A test run is never reported as passing unless every automated test in the selected run passes.
- No test asserts on printed output as its oracle.
