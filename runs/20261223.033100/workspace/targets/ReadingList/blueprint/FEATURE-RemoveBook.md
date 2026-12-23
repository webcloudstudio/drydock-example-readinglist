---
drydock_blueprint_id: 0261755f-6ec5-4866-bd8e-57ab7dc90ee3
drydock_core_id: 0261755f-6ec5-4866-bd8e-57ab7dc90ee3
---
# FEATURE: Remove Book

| Field       | Value |
|-------------|-------|
| Version     | 20261222 V1 |
| Description | Removes a book from the reading list by id. |

## Purpose

The reader removes a book. A removed book no longer appears in the list on the next read.

## Route

`DELETE /books/<id>`

| Condition | Status | Body |
|-----------|--------|------|
| Book removed | 204 | empty |
| No book has that id | 404 | JSON `{"error": <message>}` |

## Behavior

1. Call `db.books.delete(id=<id>)`.
2. If the operation returns a row, respond 204 with no body.
3. If it returns `None`, respond 404 with a JSON error message.

## Database Interface

- `FEATURE-BOOK-003` — write: delete a book by id - supplies: `id` - returns: `id`

## Programmatic Acceptance

=== AC remove-book-removes-from-list ===
Intent: Deleting a book returns 204 with no body, and the book no longer appears in the list on the next read.
Requires: python-package=werkzeug; scope=test

from app_server.testing import web_client

title = "Neuromancer"
author = "William Gibson"
client = web_client()
created = client.post("/books", json={"title": title, "author": author})
assert created.status_code == 201
book_id = created.get_json()["id"]
removed = client.delete(f"/books/{book_id}")
assert removed.status_code == 204
assert removed.data == b""
listing = client.get("/books")
assert listing.status_code == 200
ids = [book["id"] for book in listing.get_json()]
assert book_id not in ids
=== END AC remove-book-removes-from-list ===

=== AC remove-book-unknown-id-returns-404 ===
Intent: Deleting a book that has already been removed returns 404 with a JSON error message.

from app_server.testing import web_client

title = "Neuromancer"
author = "William Gibson"
client = web_client()
created = client.post("/books", json={"title": title, "author": author})
assert created.status_code == 201
book_id = created.get_json()["id"]
first = client.delete(f"/books/{book_id}")
assert first.status_code == 204
again = client.delete(f"/books/{book_id}")
assert again.status_code == 404
body = again.get_json()
assert "error" in body
=== END AC remove-book-unknown-id-returns-404 ===

## User Acceptance

- None.

## Guardrails

- Never remove a book other than the one whose id was requested.
- Never report 204 for a book that was not removed.
- Removal never reorders the remaining books.
