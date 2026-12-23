---
drydock_blueprint_id: dac8692f-0466-4cb7-95a0-e36f85686cc7
drydock_core_id: dac8692f-0466-4cb7-95a0-e36f85686cc7
---
# FEATURE: Book Remove

| Field       | Value |
|-------------|-------|
| Version     | 20261222 V1 |
| Description | A reader removes a book so it no longer appears in the list. |
| Depends On  | ARCHITECTURE.md, DATABASE.md, FEATURE-BookList.md |
| Provides    | DELETE /books/{id} |
| Phase       | 1 |

## Purpose

A reader removes a book by its identifier. A later list omits that book and keeps the order of the
remaining books.

## Status

Planned.

## Trigger

A request to `DELETE /books/{id}`.

## Sequence

1. The route receives `id` from the path.
2. The service calls `db.books.delete(id=)`.
3. If a book was removed, the route answers 204 No Content.
4. If no book has that id, the route answers 404 Not Found and changes nothing.

Removing a book does not reorder the others. Identifiers are not reused.

## Routes

- `DELETE /books/{id}` — answers 204 on removal, 404 when no book has that id.

## Reads

- None.

## Writes

- `books` — deletes the row whose `id` matches.

## Database Interface

- `FEATURE-BOOK-003` — write: remove a book by id - supplies: `id` - returns: `id`

## Programmatic Acceptance

=== AC remove-by-id ===
Intent: Deleting a book by its id answers 204, and a later list no longer shows that book.
Requires: python-package=flask; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

title = "Removal Probe Title"
author = "Removal Probe Author"
with db_session() as db:
    book = db.books.create(title=title, author=author)
    client = web_client()
    response = client.delete(f"/books/{book.id}")
    print(response.status_code)
    assert response.status_code == 204
    listing = client.get("/books")
    print(listing.status_code)
    assert listing.status_code == 200
    assert title not in listing.get_data(as_text=True)
    remaining = db.books.list()
    assert all(r.id != book.id for r in remaining)
=== END AC remove-by-id ===

=== AC remove-repeat-is-not-found ===
Intent: Deleting the same book a second time answers 404 and leaves the list unchanged.
Requires: python-package=flask; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

title = "Removal Repeat Probe Title"
with db_session() as db:
    book = db.books.create(title=title, author="Removal Repeat Author")
    client = web_client()
    first = client.delete(f"/books/{book.id}")
    print(first.status_code)
    assert first.status_code == 204
    second = client.delete(f"/books/{book.id}")
    print(second.status_code)
    assert second.status_code == 404
    listing = client.get("/books")
    assert listing.status_code == 200
    assert title not in listing.get_data(as_text=True)
=== END AC remove-repeat-is-not-found ===

=== AC remove-keeps-order ===
Intent: Removing a middle book leaves the other books in the order they were added.
Requires: python-package=flask; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

first_title = "Keep Order First Probe"
middle_title = "Keep Order Middle Probe"
last_title = "Keep Order Last Probe"
client = web_client()
with db_session() as db:
    first = db.books.create(title=first_title, author="Keep Order Author")
    middle = db.books.create(title=middle_title, author="Keep Order Author")
    last = db.books.create(title=last_title, author="Keep Order Author")
    response = client.delete(f"/books/{middle.id}")
    print(response.status_code)
    assert response.status_code == 204
    owned = [r for r in db.books.list() if r.id in (first.id, middle.id, last.id)]
    assert [r.id for r in owned] == [first.id, last.id]
    listing = client.get("/books")
    assert listing.status_code == 200
    body = listing.get_data(as_text=True)
    assert middle_title not in body
    assert body.index(first_title) < body.index(last_title)
=== END AC remove-keeps-order ===

## User Acceptance

- None.

## Guardrails

- A book is omitted from the list only through an explicit removal.
- Removal targets the book's id; a removal never deletes an unrelated book.
- Removing a book never reorders the remaining books.
