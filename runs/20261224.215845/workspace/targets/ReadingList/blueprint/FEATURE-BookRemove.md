---
drydock_blueprint_id: 144cd419-0240-4513-9dbc-5ad101e42ae0
drydock_core_id: 144cd419-0240-4513-9dbc-5ad101e42ae0
---
# FEATURE: Book Remove

| Field       | Value |
|-------------|-------|
| Version     | 20261224 V1 |
| Description | A reader removes a book so it is omitted from the next read of the reading list. |
| Provides    | DELETE /books/{id} |

## Purpose

Remove a book from the reading list. A removed book is absent from every subsequent `GET /books`.

## Status

Specified.

## Trigger

The reader removes a book with `DELETE /books/{id}`.

## Route

`DELETE /books/{id}`

- Success: status `204`, empty body.
- No book with that id, including a repeat delete of an already removed book: status `404`, JSON body `{"error": <non-empty string>}`.

## Behavior

1. Call `db.books.delete(id=<id>)`.
2. If the call returns a row, return `204` with an empty body.
3. If the call returns nothing, return `404` with an `error` field. A missing id is never reported as success.

## Database Interface

- `FEATURE-BOOKS-003` — write: remove a book by id - supplies: `id` - returns: `id`

## Programmatic Acceptance

=== AC book-remove-delete-returns-204 ===
Intent: Deleting an existing book responds 204 with an empty body.

from app_server.testing import web_client

title = "Remove Probe Title"
author = "Remove Probe Author"
client = web_client()
created = client.post("/books", json={"title": title, "author": author})
assert created.status_code == 201
book_id = created.get_json()["id"]
response = client.delete("/books/" + str(book_id))
assert response.status_code == 204
assert response.data == b""
=== END AC book-remove-delete-returns-204 ===

=== AC book-remove-absent-from-next-read ===
Intent: After a book is deleted, the next GET /books no longer contains its id.

from app_server.testing import web_client

title = "Absent Probe Title"
author = "Absent Probe Author"
client = web_client()
created = client.post("/books", json={"title": title, "author": author})
assert created.status_code == 201
book_id = created.get_json()["id"]
deleted = client.delete("/books/" + str(book_id))
assert deleted.status_code == 204
response = client.get("/books")
assert response.status_code == 200
body = response.get_json()
ids = [item["id"] for item in body]
assert book_id not in ids
=== END AC book-remove-absent-from-next-read ===

=== AC book-remove-repeat-delete-404 ===
Intent: Deleting a book that was already removed responds 404 with an error field, so a missing id is never reported as success.

from app_server.testing import web_client

title = "Repeat Probe Title"
author = "Repeat Probe Author"
client = web_client()
created = client.post("/books", json={"title": title, "author": author})
assert created.status_code == 201
book_id = created.get_json()["id"]
first = client.delete("/books/" + str(book_id))
assert first.status_code == 204
second = client.delete("/books/" + str(book_id))
assert second.status_code == 404
body = second.get_json()
assert "error" in body
assert isinstance(body["error"], str)
assert body["error"] != ""
=== END AC book-remove-repeat-delete-404 ===

## User Acceptance

- None.

## Guardrails

- Never show a removed book on a subsequent read.
- A delete of an id that matches no book is never reported as success.
