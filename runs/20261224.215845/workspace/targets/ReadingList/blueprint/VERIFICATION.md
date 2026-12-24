---
drydock_blueprint_id: 98970897-ff37-45f0-a2ea-d10ca5b14fd3
drydock_core_id: 98970897-ff37-45f0-a2ea-d10ca5b14fd3
---
# Feature: Terminal Gate

| Field       | Value |
|-------------|-------|
| Version     | 20261224 V1 |
| Description | Run the complete automated suite as the release gate through bin/test.sh. |
| Depends On  | FEATURE-AutomatedTests.md |
| Provides    | bin/test.sh |
| Phase       | 1 |

## Purpose

Provide `bin/test.sh`, a POSIX-compatible runner at the application root that executes the complete automated pytest suite and exits zero only when every test passes. This is the terminal release gate: it runs after every implementation story and its command, exit code, standard output, and standard error are preserved as evidence.

## Scope

- `bin/test.sh` is a POSIX `sh` script, invoked as `sh bin/test.sh` from the application root.
- The script runs the complete suite with `pytest -q` using the project `.venv` interpreter, without filtering, skipping, or selecting a subset of tests.
- The script's exit status is the verdict: zero only when every test passes.

## Consumed Interfaces

- pytest suite — the complete automated suite assembled by FEATURE-AutomatedTests.md.

## Behavior

- `sh bin/test.sh` runs from the application root and selects `.venv/bin/python` before invoking pytest.
- When any test fails or errors, the script exits non-zero.
- When every test passes, the script exits zero.

## Programmatic Acceptance

=== AC terminal-gate-full-suite ===
Intent: The complete automated suite run through bin/test.sh exits zero only when every test passes.
Suite: full

import os
import subprocess

result = subprocess.run(
    ["sh", "bin/test.sh"],
    capture_output=True,
    text=True,
    env={**os.environ},
)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC terminal-gate-full-suite ===

## User Acceptance

- None.

## Guardrails

- Never run a subset of the automated suite as the release gate.
- The release gate runs `sh bin/test.sh` unfiltered and its exit status is the verdict.
- Standard output and standard error of the gate run are preserved as evidence.
