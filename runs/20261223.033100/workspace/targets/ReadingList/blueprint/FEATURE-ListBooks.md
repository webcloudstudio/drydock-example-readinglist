---
drydock_blueprint_id: 8a9a8d3f-6a88-446c-852c-0b848c89dff1
drydock_core_id: 8a9a8d3f-6a88-446c-852c-0b848c89dff1
---
# FEATURE: List Books

| Field       | Value |
|-------------|-------|
| Version     | 20261222 V1 |
| Description | Lists the books on the reading list in the order they were added. |

## Purpose

The reader views the reading list. Books appear in insertion order, oldest first.

## Route

`GET /books`

| Condition | Status | Body |
|-----------|--------|------|
| Always | 200 | JSON list of `{"id": <int>, "title": <string>, "author": <string>}`, ascending by `id` |

An empty reading list returns 200 with an empty JSON list.

## Behavior

1. Call `db.books.list()`. The operation returns rows ordered by `id` ascending.
2. Serialize each row as `{"id", "title", "author"}` in that order.
3. Respond 200 with the list.

## Database Interface

- `FEATURE-BOOK-002` — read: list books in insertion order - supplies: — - returns: `id`, `title`, `author`

## Programmatic Acceptance

=== AC list-books-ascending-insertion-order ===
Intent: Books added earlier appear before books added later in the list response, and the ids are ascending.

from app_server.testing import web_client

client = web_client()
first = client.post("/books", json={"title": "First Title", "author": "First Author"})
second = client.post("/books", json={"title": "Second Title", "author": "Second Author"})
assert first.status_code == 201
assert second.status_code == 201
first_id = first.get_json()["id"]
second_id = second.get_json()["id"]
response = client.get("/books")
assert response.status_code == 200
body = response.get_json()
assert isinstance(body, list)
ids = [book["id"] for book in body]
assert first_id in ids
assert second_id in ids
assert ids.index(first_id) < ids.index(second_id)
assert ids == sorted(ids)
=== END AC list-books-ascending-insertion-order ===

=== AC list-books-matches-store-order ===
Intent: The ids returned by the list route match the rows the store returns, in the same order, so the route neither drops nor reorders books.

from app_server.testing import web_client
from persistence.testing import db_session

client = web_client()
with db_session() as db:
    stored_ids = [row.id for row in db.books.list()]
response = client.get("/books")
assert response.status_code == 200
ids = [book["id"] for book in response.get_json()]
assert ids == stored_ids
=== END AC list-books-matches-store-order ===

## User Acceptance

- None.

## Guardrails

- Never present books in an order other than the order they were added.
- Never filter, drop, or deduplicate rows returned by the store.
