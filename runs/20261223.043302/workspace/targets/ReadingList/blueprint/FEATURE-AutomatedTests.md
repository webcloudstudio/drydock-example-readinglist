---
drydock_blueprint_id: 9f1b7dde-0ecf-451f-9209-44dc3e5a844b
drydock_core_id: 9f1b7dde-0ecf-451f-9209-44dc3e5a844b
---
# FEATURE: Automated Tests

| Field       | Value |
|-------------|-------|
| Version     | 20261222 V1 |
| Description | Automated tests covering adding a book, listing books in the order added, removing a book, and rejecting an empty title or author. |

## Purpose

Provide the application's automated test suite for the four reading list behaviors. The suite
lives in `tests/test_reading_list_behaviors.py` at the application root. The builder writes each
test against the delivered HTTP routes through the `web_client` fixture, which is the client
published by `app_server.testing.web_client()`. Each behavior has at least one test:

- adding a book with a title and an author (`POST /books`)
- listing books in the order they were added (`GET /books`)
- removing a book (`DELETE /books/{id}`)
- rejecting an empty title or author (`POST /books`)

Tests run through the language foundation's `pytest -q` and do not depend on one another's
residue. Each test creates the books it asserts on.

## Database Interface

- None — persistence is owned by FEATURE-BookAdd.md, FEATURE-BookList.md, and FEATURE-BookRemove.md.

## Programmatic Acceptance

=== AC automated-tests-suite ===
Intent: The automated test module for the reading list behaviors runs to completion with every test passing.
Requires: python-package=pytest; scope=test

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "-m", "pytest", "-q", "tests/test_reading_list_behaviors.py"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC automated-tests-suite ===

=== AC automated-tests-coverage ===
Intent: The automated test module carries at least one test for each of the four reading list behaviors.

import importlib.util
import os

spec = importlib.util.spec_from_file_location(
    "reading_list_behaviors", os.path.abspath("tests/test_reading_list_behaviors.py")
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
test_functions = [name for name in dir(module) if name.startswith("test_")]
print(f"{len(test_functions)} test functions collected")
assert len(test_functions) >= 4
=== END AC automated-tests-coverage ===

## User Acceptance

- None.

## Guardrails

- Every behavior in BOOK-001 through BOOK-004 keeps at least one test in the suite; no behavior is omitted.
- Tests never skip, xfail, or filter out a failing case to make the suite pass.
- Tests assert only rows they created, never an absolute count of stored books or a store-wide ordering.
- Tests observe behavior through the delivered routes and their status codes, not through captured text.
