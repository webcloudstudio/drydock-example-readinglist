---
drydock_blueprint_id: 2cb31eb2-7fe6-460b-9364-b97c9ef02f43
drydock_core_id: 2cb31eb2-7fe6-460b-9364-b97c9ef02f43
---
# FEATURE: Add Book

| Field       | Value |
|-------------|-------|
| Version     | 20261222 V1 |
| Description | Adds a book with a title and author to the reading list. |

## Purpose

The reader adds a book by title and author. The book is stored and returned in the response.

## Route

`POST /books` with a JSON body `{"title": <string>, "author": <string>}`.

| Condition | Status | Body |
|-----------|--------|------|
| Book stored | 201 | JSON `{"id": <int>, "title": <string>, "author": <string>}` |
| Empty title or author after trimming | 400 | JSON `{"error": <message naming the empty field>}` |

## Behavior

1. Read the JSON body.
2. Call `validate_book(title, author)` from `app_server.validation`.
3. On `BookValidationError`, respond 400 with the error message in `error`. Store nothing.
4. Otherwise call `db.books.create(title=..., author=...)` with the stripped values.
5. Respond 201 with the stored book.

## Database Interface

- `FEATURE-BOOK-001` — write: create a book - supplies: `title`, `author` - returns: `id`, `title`, `author`

## Programmatic Acceptance

=== AC add-book-stores-and-returns-book ===
Intent: Posting a title and author returns 201 with the book, and the stored book has that title and author.
Requires: python-package=werkzeug; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

title = "Dune"
author = "Frank Herbert"
client = web_client()
response = client.post("/books", json={"title": title, "author": author})
assert response.status_code == 201
body = response.get_json()
assert body["title"] == title
assert body["author"] == author
with db_session() as db:
    stored = [row for row in db.books.list() if row.id == body["id"]]
assert len(stored) == 1
assert stored[0].title == title
assert stored[0].author == author
=== END AC add-book-stores-and-returns-book ===

=== AC add-book-trims-surrounding-whitespace ===
Intent: A title and author padded with surrounding spaces are stored and returned without the padding.

from app_server.testing import web_client

bare_title = "Dune"
bare_author = "Frank Herbert"
client = web_client()
response = client.post(
    "/books",
    json={"title": f"  {bare_title}  ", "author": f"  {bare_author}  "},
)
assert response.status_code == 201
body = response.get_json()
assert body["title"] == bare_title
assert body["author"] == bare_author
=== END AC add-book-trims-surrounding-whitespace ===

=== AC add-book-rejects-empty-title ===
Intent: A submission with an empty title returns 400 with a JSON error naming the title, and stores no book.

from app_server.testing import web_client
from persistence.testing import db_session

author = "Frank Herbert"
client = web_client()
with db_session() as db:
    before = {row.id for row in db.books.list()}
response = client.post("/books", json={"title": "", "author": author})
assert response.status_code == 400
body = response.get_json()
assert "error" in body
assert "title" in body["error"]
with db_session() as db:
    after = {row.id for row in db.books.list()}
assert after == before
=== END AC add-book-rejects-empty-title ===

=== AC add-book-rejects-empty-author ===
Intent: A submission with an empty author returns 400 with a JSON error naming the author, and stores no book.

from app_server.testing import web_client
from persistence.testing import db_session

title = "Dune"
client = web_client()
with db_session() as db:
    before = {row.id for row in db.books.list()}
response = client.post("/books", json={"title": title, "author": ""})
assert response.status_code == 400
body = response.get_json()
assert "error" in body
assert "author" in body["error"]
with db_session() as db:
    after = {row.id for row in db.books.list()}
assert after == before
=== END AC add-book-rejects-empty-author ===

=== AC add-book-rejects-whitespace-only-title ===
Intent: A title made only of spaces returns 400 with a JSON error naming the title, and stores no book.

from app_server.testing import web_client
from persistence.testing import db_session

blank_title = "   "
author = "Frank Herbert"
client = web_client()
with db_session() as db:
    before = {row.id for row in db.books.list()}
response = client.post("/books", json={"title": blank_title, "author": author})
assert response.status_code == 400
body = response.get_json()
assert "error" in body
assert "title" in body["error"]
with db_session() as db:
    after = {row.id for row in db.books.list()}
assert after == before
=== END AC add-book-rejects-whitespace-only-title ===

## User Acceptance

- None.

## Guardrails

- Never accept an empty title or an empty author; reject with 400 and a clear JSON error message.
- Never store a submission that failed validation.
- Never present or reorder books here; insertion order is the store's responsibility.
