---
drydock_blueprint_id: 33a3409b-a09e-4279-ac6a-ee7dbbef6553
drydock_core_id: 33a3409b-a09e-4279-ac6a-ee7dbbef6553
---
# FEATURE: Book Add

| Field       | Value |
|-------------|-------|
| Version     | 20261222 V1 |
| Description | A reader adds a book with a title and an author. |
| Depends On  | ARCHITECTURE.md, DATABASE.md |
| Provides    | POST /books |
| Phase       | 1 |

## Purpose

A reader submits a title and an author. The application stores the book, and the book appears in the
list on the next read.

## Status

Planned.

## Trigger

A form submission to `POST /books` with fields `title` and `author`.

## Sequence

1. The route receives `title` and `author` from the form.
2. The service passes non-empty values to `db.books.create(title=, author=)`.
3. The route answers 303 See Other, redirecting to `GET /books`.

Validation of empty fields is owned by FEATURE-BookValidation.md and runs before step 2.

## Routes

- `POST /books` — form fields `title`, `author`; answers 303 See Other on success.

## Reads

- None.

## Writes

- `books` — one row per submitted book, with `title` and `author`.

## Database Interface

- `FEATURE-BOOK-001` — write: store a book - supplies: `title`, `author` - returns: —

## Programmatic Acceptance

=== AC book-add-stores-and-lists ===
Intent: Submitting a title and an author stores the book, so the next list read shows both values.
Requires: python-package=flask; scope=test

from app_server.testing import web_client

title = "Add Probe Title"
author = "Add Probe Author"
client = web_client()
submitted = client.post("/books", data={"title": title, "author": author})
print(submitted.status_code)
assert submitted.status_code == 303
listing = client.get("/books")
assert listing.status_code == 200
body = listing.get_data(as_text=True)
assert title in body
assert author in body
=== END AC book-add-stores-and-lists ===

=== AC book-add-round-trip ===
Intent: A submitted book is read back from the store with the same title and author.
Requires: python-package=flask; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

title = "Round Trip Add Title"
author = "Round Trip Add Author"
client = web_client()
submitted = client.post("/books", data={"title": title, "author": author})
print(submitted.status_code)
assert submitted.status_code == 303
with db_session() as db:
    stored = [r for r in db.books.list() if r.title == title and r.author == author]
    assert stored
=== END AC book-add-round-trip ===

## User Acceptance

- None.

## Guardrails

- A book is stored only when its title and author are non-empty; validation is owned by FEATURE-BookValidation.md.
- A submitted book is never silently dropped.
