---
drydock_blueprint_id: a2b644a3-e50f-4fab-a9cd-9e843c28fe7a
drydock_core_id: a2b644a3-e50f-4fab-a9cd-9e843c28fe7a
---
# DATABASE: ReadingList

| Field       | Value |
|-------------|-------|
| Version     | 20261222 V1 |
| Description | Persistence stores and typed interfaces for the ReadingList book list. |
| Depends On  | ARCHITECTURE.md |

## Persistence Boundary

| Boundary | Rule |
|----------|------|
| Raw storage access | Only the generated `persistence/` package reaches the store. |
| Caller dependency | Features depend on declared access patterns and their DTOs, not on schemas. |
| Implementation | Generated from this file at the DATABASE build step; never written by hand. |

## Access Patterns

### FEATURE-BOOK-001 — Create a book

| Field | Value |
|-------|-------|
| Owner | FEATURE-AddBook.md |
| Access | write |
| Repository operation | `books.create` |
| Compatibility | unchanged |

Input: BookCreateInput

| Field | Type | Notes |
|-------|------|-------|
| title | str | Title of the book, stored exactly as given |
| author | str | Author of the book, stored exactly as given |

Output: BookRow

| Field | Type | Notes |
|-------|------|-------|
| id | int | Autoincrement key; insertion order |
| title | str | Stored title |
| author | str | Stored author |

### FEATURE-BOOK-002 — List books in the order added

| Field | Value |
|-------|-------|
| Owner | FEATURE-ListBooks.md |
| Access | read |
| Repository operation | `books.list` |
| Order | `id` asc |
| Compatibility | unchanged |

Input: BookListInput

| Field | Type | Notes |
|-------|------|-------|
| — | — | No filters; the operation returns every book. |

Output: BookRow

| Field | Type | Notes |
|-------|------|-------|
| id | int | Autoincrement key; insertion order |
| title | str | Stored title |
| author | str | Stored author |

### FEATURE-BOOK-003 — Delete a book by id

| Field | Value |
|-------|-------|
| Owner | FEATURE-RemoveBook.md |
| Access | write |
| Repository operation | `books.delete` |
| Match | `id` |
| Compatibility | unchanged |

Input: BookDeleteInput

| Field | Type | Notes |
|-------|------|-------|
| id | int | Identifier of the book to remove |

Output: BookDeleteOutput

| Field | Type | Notes |
|-------|------|-------|
| id | int | Identifier of the removed book |

## Schemas

## `books`

| Field | Type | Notes |
|-------|------|-------|
| id | INTEGER PK | Autoincrement identifier; reflects insertion order |
| title | TEXT NOT NULL | Book title |
| author | TEXT NOT NULL | Book author |

## Config (.env)

| Key | Type | Required | Notes |
|-----|------|----------|-------|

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

=== AC database-books-create ===
Intent: Creating a book stores it, and a later list read returns the same title and author for that book.

from persistence.testing import db_session

title = "Dune"
author = "Frank Herbert"
with db_session() as db:
    created = db.books.create(title=title, author=author)
    rows = db.books.list()
    matches = [row for row in rows if row.id == created.id]
    assert len(matches) == 1
    assert matches[0].title == title
    assert matches[0].author == author
=== END AC database-books-create ===

=== AC database-books-list-order ===
Intent: Books listed later appear in the order they were created, so an earlier book precedes a later one.

from persistence.testing import db_session

with db_session() as db:
    first = db.books.create(title="First Title", author="First Author")
    second = db.books.create(title="Second Title", author="Second Author")
    rows = db.books.list()
    ids = [row.id for row in rows]
    assert first.id in ids
    assert second.id in ids
    assert ids.index(first.id) < ids.index(second.id)
=== END AC database-books-list-order ===

=== AC database-books-delete ===
Intent: Deleting a book by id removes it from later list reads, and deleting it again reports that nothing matched.

from persistence.testing import db_session

title = "Neuromancer"
author = "William Gibson"
with db_session() as db:
    created = db.books.create(title=title, author=author)
    removed = db.books.delete(id=created.id)
    assert removed is not None
    assert removed.id == created.id
    rows = db.books.list()
    assert all(row.id != created.id for row in rows)
    missing = db.books.delete(id=created.id)
    assert missing is None
=== END AC database-books-delete ===

## User Acceptance

- None.

## Guardrails

- The persistence layer stores title and author exactly as the caller supplies them. Rejecting empty fields belongs to the calling story and its criteria, not to this contract.
