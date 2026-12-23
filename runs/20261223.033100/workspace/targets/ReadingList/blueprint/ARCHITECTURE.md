---
drydock_blueprint_id: 483c6b9b-ff5b-432f-8035-559d7b6435d8
drydock_core_id: 483c6b9b-ff5b-432f-8035-559d7b6435d8
---
# ARCHITECTURE: ReadingList

| Field       | Value |
|-------------|-------|
| Version     | 20261222 V1 |
| Description | Module layout, route ownership, and persistence boundaries for the ReadingList web application. |

## Purpose

ReadingList is a Flask web application. The `app_server` package holds the application factory and
the book routes. Persistence is reached only through the generated `persistence` package, which the
DATABASE step builds from `DATABASE.md`.

## Application Factory

- `app_server/__init__.py` defines `create_app() -> Flask`. It returns a configured Flask application.
- `app_server/testing.py` defines `web_client()`, which returns a Flask test client for `create_app()`.
- Route stories add their route registration to `create_app` when they build. The foundation adds no routes.
- At startup, `app_server` copies and calls `require_environment` from the shipped Python environment
  check before any third-party import. Startup never installs dependencies.

## Modules

| Module | Owner | Responsibility | May access |
|--------|-------|----------------|------------|
| `app_server/__init__.py` | foundation | `create_app()`; route registration calls added by route stories | Flask, route modules |
| `app_server/testing.py` | foundation | `web_client()` | `create_app` |
| `app_server/validation.py` | book-validation | `validate_book`, `BookValidationError` | standard library only |
| `app_server/books.py` | add-book, list-books, remove-book | Blueprint `books_bp` with `POST /books`, `GET /books`, `DELETE /books/<id>` | `app_server.validation`, `persistence` |
| `app_server/pages.py` | reading-list-screen | `GET /` browser page | `app_server.books` service calls only |
| `persistence/` | DATABASE step (generated) | Declared `books` operations | SQLite engine via DSN |

## Route Ownership

| Route | Story | Owner module |
|-------|-------|--------------|
| `POST /books` | add-book | `app_server/books.py` |
| `GET /books` | list-books | `app_server/books.py` |
| `DELETE /books/<id>` | remove-book | `app_server/books.py` |
| `GET /` | reading-list-screen | `app_server/pages.py` |

## Persistence Boundary

| Boundary | Owner | Rule |
|----------|-------|------|
| Raw store access | `persistence/` (generated) | Only the generated package reaches the store. |
| Store selection | `persistence` configuration | `DATABASE_URL`, else `DATABASE_PATH`, else `data/app.db`. |
| Caller access | `app_server/books.py` | Calls `db.books.create`, `db.books.list`, `db.books.delete` only. |
| Schema | `DATABASE.md` | Changed only by editing `DATABASE.md` and rebuilding. |

## Configuration

- No `.env` keys are declared. The only configuration is the persistence DSN resolution above.

## File Stores

- None. The application writes no files other than the SQLite store.

## External Services

- None.

## Interaction Flow

`browser or client → app_server routes → app_server.validation (submissions) → persistence db.books.<op> → SQLite`.

## Programmatic Acceptance

=== AC foundation-create-app ===
Intent: The application factory returns a Flask application instance.
Requires: python-package=flask; scope=runtime

from flask import Flask
from app_server import create_app

app = create_app()
assert isinstance(app, Flask)
=== END AC foundation-create-app ===

=== AC foundation-web-client ===
Intent: The test client helper returns a client that is an instance of the Werkzeug test client, so requests can be issued in process.
Requires: python-package=werkzeug; scope=test

from werkzeug.test import Client
from app_server.testing import web_client

client = web_client()
assert isinstance(client, Client)
=== END AC foundation-web-client ===

=== AC foundation-pyproject ===
Intent: The project dependency manifest declares Flask as a runtime dependency.

import tomllib
from pathlib import Path

manifest = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))
dependencies = manifest["project"]["dependencies"]
assert any(dep.lower().startswith("flask") for dep in dependencies)
=== END AC foundation-pyproject ===

## User Acceptance

- None.

## Guardrails

- Rejecting empty titles and authors belongs to `app_server/validation.py` and the add-book route, not to the persistence layer.
- Books are listed in insertion order (ascending `id`); no route reorders them.
- No route or persistence code is added by the foundation.
- Dependencies are never installed automatically at application startup.
