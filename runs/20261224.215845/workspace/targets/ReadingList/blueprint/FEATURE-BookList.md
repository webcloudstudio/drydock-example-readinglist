---
drydock_blueprint_id: 9f4fa1e6-3c97-43a7-9a66-c9fbcfff63da
drydock_core_id: 9f4fa1e6-3c97-43a7-9a66-c9fbcfff63da
---
# FEATURE: Book List

| Field       | Value |
|-------------|-------|
| Version     | 20261224 V1 |
| Description | A reader views the reading list with books in the order they were added. |
| Provides    | GET /books |

## Purpose

Show the reading list. Books are presented in insertion order, which is ascending `id` because the store assigns ids sequentially.

## Status

Specified.

## Trigger

The reader requests the reading list through `GET /books`.

## Route

`GET /books`

- Success: status `200`, JSON array of objects `{"id": <integer>, "title": <string>, "author": <string>}`.
- The array is ordered by ascending `id`.

## Behavior

1. Call `db.books.list()`.
2. Return the rows as the JSON array, in the order returned.

## Database Interface

- `FEATURE-BOOKS-002` — read: list books in insertion order - supplies: — - returns: `id`, `title`, `author`

## Programmatic Acceptance

=== AC book-list-get-returns-array ===
Intent: GET /books responds 200 with a JSON array.

from app_server.testing import web_client

client = web_client()
response = client.get("/books")
assert response.status_code == 200
body = response.get_json()
assert isinstance(body, list)
=== END AC book-list-get-returns-array ===

=== AC book-list-shows-added-in-order ===
Intent: Two books added in sequence appear in GET /books in the order they were added, and the full list is in ascending id order.

from app_server.testing import web_client

first_title = "List Order First"
first_author = "List Order Author One"
second_title = "List Order Second"
second_author = "List Order Author Two"
client = web_client()
first = client.post("/books", json={"title": first_title, "author": first_author})
assert first.status_code == 201
second = client.post("/books", json={"title": second_title, "author": second_author})
assert second.status_code == 201
first_book = first.get_json()
second_book = second.get_json()
response = client.get("/books")
assert response.status_code == 200
body = response.get_json()
ids = [item["id"] for item in body]
assert first_book["id"] in ids
assert second_book["id"] in ids
assert ids.index(first_book["id"]) < ids.index(second_book["id"])
assert ids == sorted(ids)
=== END AC book-list-shows-added-in-order ===

=== AC book-list-listed-fields-match ===
Intent: A book in GET /books carries the title and author it was stored with.

from app_server.testing import web_client

title = "List Fields Title"
author = "List Fields Author"
client = web_client()
created = client.post("/books", json={"title": title, "author": author})
assert created.status_code == 201
book = created.get_json()
response = client.get("/books")
assert response.status_code == 200
body = response.get_json()
listed = [item for item in body if item["id"] == book["id"]]
assert len(listed) == 1
assert listed[0]["title"] == title
assert listed[0]["author"] == author
=== END AC book-list-listed-fields-match ===

## User Acceptance

- None.

## Guardrails

- Never present books in an order other than the order they were added.
- Never show a removed book on a subsequent read.
