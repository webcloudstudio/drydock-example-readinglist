---
drydock_blueprint_id: 11a0a6a8-5e51-441a-981f-1e1ace68bb7c
drydock_core_id: 11a0a6a8-5e51-441a-981f-1e1ace68bb7c
---
# DATABASE: ReadingList

| Field       | Value |
|-------------|-------|
| Version     | 20261224 V1 |
| Description | Persistence store and typed repository interfaces for the ReadingList reading list. |
| Depends On  | ARCHITECTURE.md |
| Provides    | books.create, books.list, books.delete |
| Build Order | |

## Persistence Boundary

| Boundary | Rule |
|----------|------|
| Raw storage access | Only the generated `persistence/` package reaches the store. |
| Caller dependency | Features depend on declared access patterns and their DTOs, not on schemas. |
| Implementation | Generated from this file at the DATABASE build step; never written by hand. |

## Access Patterns

### FEATURE-BOOKS-001 — Create a book

| Field | Value |
|-------|-------|
| Owner | FEATURE-BookEntry.md |
| Access | write |
| Repository operation | `books.create` |
| Compatibility | unchanged |

Input: BooksCreateInput

| Field | Type |
|-------|------|
| title | str |
| author | str |

Output: BookRow

| Field | Type |
|-------|------|
| id | int |
| title | str |
| author | str |

### FEATURE-BOOKS-002 — List books in insertion order

| Field | Value |
|-------|-------|
| Owner | FEATURE-BookList.md |
| Access | read |
| Repository operation | `books.list` |
| Kind | list |
| Order | `id` asc |
| Compatibility | unchanged |

Input: BooksListInput

| Field | Type |
|-------|------|
| — | — |

Output: BookRow

| Field | Type |
|-------|------|
| id | int |
| title | str |
| author | str |

### FEATURE-BOOKS-003 — Remove a book by id

| Field | Value |
|-------|-------|
| Owner | FEATURE-BookRemove.md |
| Access | write |
| Repository operation | `books.delete` |
| Match | `id` |
| Compatibility | unchanged |

Input: BooksDeleteInput

| Field | Type |
|-------|------|
| id | int |

Output: BooksDeleteOutput

| Field | Type |
|-------|------|
| id | int |

## Schemas

## `books`

| Field  | Type | Notes |
|--------|------|-------|
| id     | INTEGER PK | Surrogate key; ascending id is insertion order. |
| title  | TEXT NOT NULL | Book title as submitted. |
| author | TEXT NOT NULL | Book author as submitted. |

## Config (.env)

| Key | Type | Required | Notes |
|-----|------|----------|-------|
| DATABASE_PATH | str | No | SQLite file path for the store; defaults to `data/app.db`. |

## File Stores

| Store | Root dir | Notes |
|-------|----------|-------|

## External Services

| Service | Wrapper | Notes |
|---------|---------|-------|

## External Libraries

| Library | Ownership | Distribution | Consumer Contract |
|---------|-----------|--------------|-------------------|

## Programmatic Acceptance

=== AC books-create-round-trip ===
Intent: Creating a book returns it with the submitted title and author, and a separate list read returns the same book with those values.

from persistence.testing import db_session

title = "Round Trip Title"
author = "Round Trip Author"
with db_session() as db:
    row = db.books.create(title=title, author=author)
    assert row.title == title
    assert row.author == author
    rows = db.books.list()
    matches = [r for r in rows if r.id == row.id]
    assert len(matches) == 1
    assert matches[0].title == title
    assert matches[0].author == author
=== END AC books-create-round-trip ===

=== AC books-list-insertion-order ===
Intent: Books created in sequence appear in the list in the order they were created, asserted only on the rows this criterion owns.

from persistence.testing import db_session

first_title = "Order Probe First"
first_author = "Order Probe Author One"
second_title = "Order Probe Second"
second_author = "Order Probe Author Two"
with db_session() as db:
    first = db.books.create(title=first_title, author=first_author)
    second = db.books.create(title=second_title, author=second_author)
    rows = db.books.list()
    ids = [r.id for r in rows]
    assert first.id in ids
    assert second.id in ids
    assert ids.index(first.id) < ids.index(second.id)
=== END AC books-list-insertion-order ===

=== AC books-delete-removes-row ===
Intent: Deleting a book by id returns that id, and a later list read no longer contains the book; a repeat delete of the same id finds nothing.

from persistence.testing import db_session

title = "Delete Probe Title"
author = "Delete Probe Author"
with db_session() as db:
    book = db.books.create(title=title, author=author)
    deleted = db.books.delete(id=book.id)
    assert deleted.id == book.id
    rows = db.books.list()
    assert book.id not in [r.id for r in rows]
    again = db.books.delete(id=book.id)
    assert again is None
=== END AC books-delete-removes-row ===

## User Acceptance

- None.

## Guardrails

- A removed book must never appear in a subsequent list read.
- Books must be listed in the order they were added; the list order is ascending `id`.
- The persistence layer stores submitted title and author values as given; rejection of empty values belongs to the calling story, and a rejected submission must never be stored.
