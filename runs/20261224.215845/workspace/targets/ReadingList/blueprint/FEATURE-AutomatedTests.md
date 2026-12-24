---
drydock_blueprint_id: 49d6c402-cf3f-44f8-9c59-44dd12e4f923
drydock_core_id: 49d6c402-cf3f-44f8-9c59-44dd12e4f923
---
# Feature: Automated Tests

| Field       | Value |
|-------------|-------|
| Version     | 20261224 V1 |
| Description | Pytest suite covering adding, listing, removing, and rejecting books. |
| Depends On  | FEATURE-BookEntry.md, FEATURE-BookValidation.md, FEATURE-BookList.md, FEATURE-BookRemove.md |
| Provides    | pytest suite |
| Phase       | 1 |

## Purpose

Provide the automated pytest suite for the Reading List application. Each behavior story owns its own acceptance criteria; this feature assembles the project's pytest suite so that every behavior has test coverage that runs through `pytest -q`.

## Scope

- One pytest module per behavior: adding a book, rejecting an empty title or author, listing books in insertion order, and removing a book.
- Tests run against the application built by the behavior stories, through the `web_client` fixture published by the Flask foundation and the `db_session` fixture published by the persistence foundation.
- Tests arrange their own data and do not depend on ordering or residue from other tests.

## Consumed Interfaces

- `POST /books` — submit a title and author.
- `GET /books` — read the reading list in insertion order.
- `DELETE /books/{id}` — remove a book by id.

## Behavior

- The suite collects and runs with `pytest -q` from the application root.
- A failing test fails the suite; the suite reports failure through its exit status.
- Each test creates the books it needs and asserts only on rows it owns.

## Programmatic Acceptance

=== AC automated-tests-suite-collects ===
Intent: The pytest suite is present at the application root and collects the behavior tests without executing any product code beyond import.

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "-m", "pytest", "--collect-only", "-q"],
    capture_output=True,
    text=True,
    env={**os.environ},
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC automated-tests-suite-collects ===

## User Acceptance

- None.

## Guardrails

- The suite must never be run as a filtered subset as the release gate; the terminal gate runs the complete suite.
- Tests must not depend on ordering or on rows created by other tests.
- A test must never assert an absolute aggregate such as a total count or a latest value of the shared store.
