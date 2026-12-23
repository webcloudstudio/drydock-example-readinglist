---
drydock_blueprint_id: fad14159-c5c1-4f12-a5d7-7b3649195abc
drydock_core_id: fad14159-c5c1-4f12-a5d7-7b3649195abc
---
# FEATURE: Book Validation

| Field       | Value |
|-------------|-------|
| Version     | 20261222 V1 |
| Description | An empty title or author is rejected with a reason naming the empty field. |
| Depends On  | FEATURE-BookAdd.md |
| Provides    | POST /books validation |
| Phase       | 1 |

## Purpose

A submission whose title or author is empty or whitespace-only is rejected. The response names the
empty field, and the book is not stored.

## Status

Planned.

## Trigger

A form submission to `POST /books` in which `title` or `author` is empty or whitespace-only.

## Sequence

1. The service trims `title` and `author`.
2. If either is empty, the route answers 400 Bad Request with a message naming the empty field
   (`title` or `author`). No store call is made.
3. Otherwise the submission proceeds to FEATURE-BookAdd.md.

When both fields are empty, the message names `title` first.

## Routes

- `POST /books` — answers 400 Bad Request for an empty or whitespace-only field.

## Reads

- None.

## Writes

- None on rejection.

## Database Interface

- `FEATURE-BOOK-001` — write: store a book only after validation passes - supplies: `title`, `author` - returns: —

## Programmatic Acceptance

=== AC reject-empty-title ===
Intent: A submission with an empty title is rejected with status 400, its message names the title, and nothing is stored.
Requires: python-package=flask; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

author = "Validation Probe Empty Title Author"
client = web_client()
response = client.post("/books", data={"title": "", "author": author})
print(response.status_code)
print(response.get_data(as_text=True))
assert response.status_code == 400
assert "title" in response.get_data(as_text=True).lower()
with db_session() as db:
    stored = [r for r in db.books.list() if r.author == author]
    assert stored == []
=== END AC reject-empty-title ===

=== AC reject-empty-author ===
Intent: A submission with an empty author is rejected with status 400, its message names the author, and nothing is stored.
Requires: python-package=flask; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

title = "Validation Probe Empty Author Title"
client = web_client()
response = client.post("/books", data={"title": title, "author": ""})
print(response.status_code)
print(response.get_data(as_text=True))
assert response.status_code == 400
assert "author" in response.get_data(as_text=True).lower()
with db_session() as db:
    stored = [r for r in db.books.list() if r.title == title]
    assert stored == []
=== END AC reject-empty-author ===

=== AC reject-whitespace-title ===
Intent: A submission whose title is only whitespace is rejected with status 400 and nothing is stored.
Requires: python-package=flask; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

author = "Validation Probe Whitespace Author"
client = web_client()
response = client.post("/books", data={"title": "   ", "author": author})
print(response.status_code)
assert response.status_code == 400
with db_session() as db:
    stored = [r for r in db.books.list() if r.author == author]
    assert stored == []
=== END AC reject-whitespace-title ===

## User Acceptance

- None.

## Guardrails

- Never accept an empty title or empty author; reject the submission and report the reason.
- A rejected submission stores nothing.
- The rejection message names the empty field.
