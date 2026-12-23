---
drydock_blueprint_id: a2230c32-8bfd-48a9-baa3-b94a1a3748a0
drydock_core_id: a2230c32-8bfd-48a9-baa3-b94a1a3748a0
---
# FEATURE: Book List

| Field       | Value |
|-------------|-------|
| Version     | 20261222 V1 |
| Description | A reader views books in the order they were added. |
| Depends On  | ARCHITECTURE.md, DATABASE.md, FEATURE-BookAdd.md |
| Provides    | GET /books |
| Phase       | 1 |

## Purpose

A reader views every stored book in the order it was added.

## Status

Planned.

## Trigger

A request to `GET /books`.

## Sequence

1. The route calls the service list operation.
2. The service calls `db.books.list()`, which returns rows in ascending `id` order.
3. The route renders every returned book in that order and answers 200.

## Routes

- `GET /books` — answers 200 with every stored book in insertion order.

## Reads

- `books` — `id`, `title`, `author`, ordered by `id` ascending.

## Writes

- None.

## Database Interface

- `FEATURE-BOOK-002` — read: list books in the order added - supplies: — - returns: `id`, `title`, `author`

## Programmatic Acceptance

=== AC book-list-insertion-order ===
Intent: Two books added in sequence appear in the list in the order they were added.
Requires: python-package=flask; scope=test

from app_server.testing import web_client

first = "Ordering Probe First Title"
second = "Ordering Probe Second Title"
client = web_client()
for title in (first, second):
    submitted = client.post("/books", data={"title": title, "author": "Order Probe Author"})
    print(submitted.status_code)
    assert submitted.status_code == 303
listing = client.get("/books")
print(listing.status_code)
assert listing.status_code == 200
body = listing.get_data(as_text=True)
assert first in body
assert second in body
assert body.index(first) < body.index(second)
=== END AC book-list-insertion-order ===

=== AC book-list-store-order ===
Intent: The store returns books created in sequence with ascending identifiers, matching insertion order.
Requires: python-package=flask; scope=test

from persistence.testing import db_session

first_title = "Store Order Probe First"
second_title = "Store Order Probe Second"
with db_session() as db:
    first = db.books.create(title=first_title, author="Store Order Author")
    second = db.books.create(title=second_title, author="Store Order Author")
    owned = [r for r in db.books.list() if r.id in (first.id, second.id)]
    assert [r.title for r in owned] == [first_title, second_title]
    assert [r.id for r in owned] == sorted([first.id, second.id])
=== END AC book-list-store-order ===

## User Acceptance

- None.

## Guardrails

- Books are presented strictly in the order they were added; no reordering by title or author.
- A book is never omitted from the list except through an explicit removal.
