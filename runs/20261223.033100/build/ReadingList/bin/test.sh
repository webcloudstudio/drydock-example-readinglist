#!/bin/sh
# POSIX test runner for ReadingList. Run from anywhere: `sh bin/test.sh`.
# Exits zero only when every automated test passes (pytest's exit status is propagated).
# Uses the project's .venv interpreter explicitly rather than whatever python is on PATH.
# Never installs dependencies; create the environment with: uv sync

set -eu

app_root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
python="$app_root/.venv/bin/python"

if [ ! -x "$python" ]; then
    echo "error: project environment not found at $python." >&2
    echo "Install the declared dependencies with: cd \"$app_root\" && uv sync" >&2
    exit 1
fi

cd "$app_root"
exec "$python" -m pytest -q
