---
drydock_blueprint_id: 68344fc5-5909-4104-8a93-021ca65dde3a
drydock_core_id: 68344fc5-5909-4104-8a93-021ca65dde3a
---
# FEATURE: Book Entry

| Field       | Value |
|-------------|-------|
| Version     | 20261224 V1 |
| Description | A reader adds a book with a title and an author and sees it stored. |
| Provides    | POST /books |

## Purpose

A reader submits a title and an author so the book is stored on the reading list. The route calls the book service, which stores the book through `db.books.create`.

## Status

Specified.

## Trigger

The reader submits a new book to `POST /books`.

## Route

`POST /books` accepts a JSON body `{"title": <string>, "author": <string>}`.

- Success: status `201`, JSON body `{"id": <integer>, "title": <string>, "author": <string>}`. The title and author are the submitted values, unchanged.
- This feature accepts non-empty title and author values. Rejection of empty or whitespace-only values is owned by FEATURE-BookValidation.md.

## Behavior

1. Read `title` and `author` from the JSON body.
2. Call `db.books.create(title=..., author=...)`.
3. Return the stored row as the `201` response body.

## Database Interface

- `FEATURE-BOOKS-001` — write: create a book - supplies: `title`, `author` - returns: `id`, `title`, `author`

## Programmatic Acceptance

=== AC book-entry-post-returns-201 ===
Intent: Submitting a title and author to POST /books responds 201 with the stored book carrying the submitted title and author and an integer id.

from app_server.testing import web_client

title = "Entry Probe Title"
author = "Entry Probe Author"
client = web_client()
response = client.post("/books", json={"title": title, "author": author})
assert response.status_code == 201
body = response.get_json()
assert body["title"] == title
assert body["author"] == author
assert isinstance(body["id"], int)
=== END AC book-entry-post-returns-201 ===

=== AC book-entry-stored-round-trip ===
Intent: A book accepted by POST /books is read back from the store with the submitted title and author under the id the response returned.

from app_server.testing import web_client
from persistence.testing import db_session

title = "Stored Probe Title"
author = "Stored Probe Author"
client = web_client()
response = client.post("/books", json={"title": title, "author": author})
assert response.status_code == 201
created = response.get_json()
with db_session() as db:
    rows = db.books.list()
matches = [r for r in rows if r.id == created["id"]]
assert len(matches) == 1
assert matches[0].title == title
assert matches[0].author == author
=== END AC book-entry-stored-round-trip ===

## User Acceptance

- None.

## Guardrails

- The stored title and author are exactly the submitted values.
- A submission that is not stored is never reported as created.
