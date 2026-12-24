#!/bin/sh
# ReadingList test runner.
# Runs the complete automated suite from the application root and exits with
# pytest's status. Standard output and standard error pass through unchanged.
set -eu

SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)
APP_ROOT=$(cd "$SCRIPT_DIR/.." && pwd)
cd "$APP_ROOT"

PYTHON=.venv/bin/python
if [ ! -x "$PYTHON" ]; then
    echo "error: $APP_ROOT/$PYTHON not found." >&2
    echo "Create the environment with 'uv venv' and install dependencies with 'uv sync'." >&2
    exit 1
fi

exec "$PYTHON" -m pytest -q
