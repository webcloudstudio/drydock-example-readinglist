---
drydock_blueprint_id: 5d9b6081-5649-4ab6-9710-7518dccdd8d6
drydock_core_id: 5d9b6081-5649-4ab6-9710-7518dccdd8d6
---
# ARCHITECTURE: ReadingList

| Field       | Value |
|-------------|-------|
| Version     | 20261222 V1 |
| Description | Modules, routes, boundaries, and interfaces for the ReadingList web application. |
| Depends On  | COMPASS.md, DATABASE.md |
| Provides    | create_app |
| Phase       | 1 |

## Purpose

ReadingList is a Flask web application. A reader adds a book with a title and author, views books
in the order added, and removes a book. The application runs in-process through `create_app()` and
persists books through the generated persistence package.

## Modules

| Module | Responsibility |
|--------|----------------|
| `app_server/__init__.py` | Exports `create_app() -> Flask`. Registers routes, error handlers, and the configured database handle. Does not invent routes or settings. |
| `app_server/config.py` | Resolves the store location: `DATABASE_URL`, then `DATABASE_PATH`, then `data/app.db`. Owns the configuration boundary. |
| `app_server/routes.py` | HTTP routes for `GET /books`, `POST /books`, and `DELETE /books/{id}`. Calls services only. |
| `app_server/services.py` | Book validation and book operations. Calls `db.books.<operation>(...)` only. |
| `app_server/testing.py` | `web_client()` returns the Flask test client for the application built by `create_app()`. |
| `persistence/` | Generated from DATABASE.md at the DATABASE step. Application code never imports the SQL driver. |
| `bin/test.sh` | POSIX sh runner at the application root. Runs `pytest -q` inside `.venv` and returns pytest's exit status. |
| `tests/` | The project's automated pytest suite. |

## Routes

| Method | Path | Handler | Success | Failure |
|--------|------|---------|---------|---------|
| GET | `/books` | list books | 200, books in insertion order | — |
| POST | `/books` | add book from form fields `title`, `author` | 303 See Other, redirect to `/books` | 400 when a field is empty or whitespace-only; nothing stored |
| DELETE | `/books/{id}` | remove book by id | 204 No Content | 404 when no book has that id |

## Routing and Data Flow

`route → service → db.books.<operation>(...)`

- Routes parse request input and map results to responses. Routes hold no persistence code.
- Services enforce validation and call the generated persistence methods.
- Persistence is reached only through `persistence.open_database(dsn)` and the declared operations
  `books.create`, `books.list`, and `books.delete`.

## Module Ownership Table

| Boundary | Owner module | Low-level access permitted |
|----------|--------------|----------------------------|
| Persistence | `persistence/` (generated) | Only the generated package reaches the store. The SQL driver is never imported by application code. |
| Configuration | `app_server/config.py` | Reads `DATABASE_URL`, `DATABASE_PATH`, and the `data/app.db` default. No other module reads these keys. |
| File store | None | The application declares no file store. |
| External service | None | The application declares no external service. |

## Interfaces

- `app_server.create_app() -> Flask`: builds the application and registers the routes above.
  It opens the store with `open_database(dsn)` and does not create schema.
- `app_server.testing.web_client()`: returns `create_app().test_client()` with `TESTING` enabled.
- `persistence.open_database(dsn)`, `db.books.create(title=, author=)`, `db.books.list()`,
  `db.books.delete(id=)`: as declared in DATABASE.md.

## Technical Decisions

- Test runner: `bin/test.sh` is the delivery entry point. It runs `pytest -q` from the application
  root inside `.venv` and returns pytest's exit status.
- Environment: `pyproject.toml` declares dependencies and a committed `uv.lock` pins them. The
  application copies `check_environment.py` and calls `require_environment` before third-party
  imports. Root executables and `bin/` launchers select `.venv/bin/python`. Dependencies are never
  installed at startup.
- Persistence: SQLite through the generated persistence package. The store location resolves as
  `DATABASE_URL`, then `DATABASE_PATH`, then `data/app.db`.
- Response contract: validation failure answers 400 with a message naming the empty field.
  Successful submission answers 303 See Other. Removal answers 204; a removal for an id that
  matches no book answers 404.

## Programmatic Acceptance

=== AC arch-create-app ===
Intent: The application factory returns a Flask application instance.
Requires: python-package=flask; scope=test

from app_server import create_app
from flask import Flask

app = create_app()
assert isinstance(app, Flask)
=== END AC arch-create-app ===

=== AC arch-web-client ===
Intent: The published client callable returns a test client that answers an unregistered path with 404.
Requires: python-package=flask; scope=test

from app_server.testing import web_client

client = web_client()
response = client.get("/no-such-route-probe")
assert response.status_code == 404
=== END AC arch-web-client ===

=== AC arch-runner-syntax ===
Intent: The application root provides a POSIX sh test runner that parses without error.

import subprocess

result = subprocess.run(["sh", "-n", "bin/test.sh"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC arch-runner-syntax ===

## User Acceptance

- None.

## Guardrails

- Routes never contain persistence code; every store access goes through `db.books.<operation>(...)`.
- Application code never imports the SQL driver or writes SQL.
- Dependencies are never installed automatically at application startup.
- `bin/test.sh` never reports success unless pytest exits zero.
