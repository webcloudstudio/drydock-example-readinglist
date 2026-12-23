---
drydock_blueprint_id: 6b8689e2-4fd6-4a63-bc77-0fde17f6de38
drydock_core_id: 6b8689e2-4fd6-4a63-bc77-0fde17f6de38
---
# FEATURE: Test Runner

| Field       | Value |
|-------------|-------|
| Version     | 20261222 V1 |
| Description | Terminal verification: the complete automated test suite passes through the POSIX bin/test.sh runner. |

## Purpose

Provide the terminal verification gate for the reading list. The application provides a
POSIX-compatible `bin/test.sh` at the application root that runs the complete automated test suite
with `pytest -q` inside `.venv`, and returns pytest's exit status. This story is the last story in
the build order and runs after every implementation story and the automated tests story.

The scoring entry point `sources/full_test.sh` dispatches to `bin/test.sh` from the application
root. Its exit code and output are preserved as build evidence, which is the single gate for
st-001.

## Database Interface

- None — persistence is owned by FEATURE-BookAdd.md, FEATURE-BookList.md, FEATURE-BookRemove.md, and FEATURE-BookValidation.md.

## Programmatic Acceptance

=== AC test-runner-full-suite ===
Intent: The complete automated test suite of the delivered application passes when run through its bin/test.sh runner from the application root.
Suite: full

import subprocess
import sys

result = subprocess.run(
    ["sh", "sources/full_test.sh"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC test-runner-full-suite ===

## User Acceptance

- None.

## Guardrails

- `sources/full_test.sh` is run unmodified; it is never filtered, skipped, or reinterpreted.
- `bin/test.sh` is the only delivery gate; the suite is never reported as passing unless `bin/test.sh` exits zero.
- The runner's standard output, standard error, and exit code are preserved as build evidence.
