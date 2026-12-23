#!/bin/sh
# bin/test.sh — runs the complete ReadingList automated test suite.
#
# Runs `pytest -q` from the application root using the project's .venv interpreter
# and exits with pytest's exit status. Exits zero only when every automated test passes.
# Dependencies are never installed here; create the environment with:
#   uv venv .venv && uv sync

set -u

APP_ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd) || exit 1
cd "$APP_ROOT" || exit 1

PYTHON="$APP_ROOT/.venv/bin/python"

if [ ! -x "$PYTHON" ]; then
    echo "error: project environment not found at $PYTHON." >&2
    echo "Install the declared project dependencies with: uv venv .venv && uv sync" >&2
    exit 1
fi

"$PYTHON" -m pytest -q
exit $?
