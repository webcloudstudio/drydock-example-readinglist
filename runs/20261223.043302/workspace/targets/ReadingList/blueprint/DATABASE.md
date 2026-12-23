---
drydock_blueprint_id: 85e6db81-5b72-4177-b30a-a6df810cac62
drydock_core_id: 85e6db81-5b72-4177-b30a-a6df810cac62
---
# DATABASE: ReadingList

| Field | Value |
|-------|-------|
| Version | 20261222 V1 |
| Description | Persistence stores and typed interfaces for ReadingList. |
| Depends On | ARCHITECTURE.md |
| Provides | books.create, books.list, books.delete |
| Build Order | |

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
| Owner | DATABASE.md |
| Access | write |
| Repository operation | `books.create` |
| Kind | create |
| Compatibility | unchanged |

Input: BooksCreateInput

| Field | Type | Notes |
|-------|------|-------|
| title | str | Book title |
| author | str | Book author |

Output: BookRecord

| Field | Type | Notes |
|-------|------|-------|
| id | int | Assigned by the store |
| title | str | Book title |
| author | str | Book author |

### FEATURE-BOOK-002 — List books in the order added

| Field | Value |
|-------|-------|
| Owner | FEATURE-BookList.md |
| Access | read |
| Repository operation | `books.list` |
| Kind | list |
| Order | `id` asc |
| Compatibility | unchanged |

Input: BooksListInput

| Field | Type | Notes |
|-------|------|-------|
| — | — | Takes no arguments. |

Output: BookRecord

| Field | Type | Notes |
|-------|------|-------|
| id | int | Assigned by the store |
| title | str | Book title |
| author | str | Book author |

### FEATURE-BOOK-003 — Remove a book by id

| Field | Value |
|-------|-------|
| Owner | FEATURE-BookRemove.md |
| Access | write |
| Repository operation | `books.delete` |
| Kind | delete |
| Match | `id` |
| Compatibility | unchanged |

Input: BooksDeleteInput

| Field | Type | Notes |
|-------|------|-------|
| id | int | Identifier of the book to remove |

Output: BooksDeleteOutput

| Field | Type | Notes |
|-------|------|-------|
| id | int | Identifier of the removed book |

## Schemas

## `books`

| Field | Type | Notes |
|-------|------|-------|
| id | INTEGER PK | Insertion-ordered sequence assigned by the store |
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

=== AC books-create ===
Intent: Creating a book stores its title and author and returns the stored row, which the list then shows with the same values.

from persistence.testing import db_session

title = "Dune"
author = "Frank Herbert"
with db_session() as db:
    row = db.books.create(title=title, author=author)
    assert isinstance(row.id, int)
    listed = db.books.list()
    match = [r for r in listed if r.id == row.id]
    assert len(match) == 1
    assert match[0].title == title
    assert match[0].author == author
=== END AC books-create ===

=== AC books-list ===
Intent: Listing books returns the books created by the criterion in ascending id order, matching the order they were added.

from persistence.testing import db_session

first_title, first_author = "Dune", "Frank Herbert"
second_title, second_author = "Emma", "Jane Austen"
with db_session() as db:
    first = db.books.create(title=first_title, author=first_author)
    second = db.books.create(title=second_title, author=second_author)
    listed = db.books.list()
    owned = [r for r in listed if r.id in (first.id, second.id)]
    assert [r.id for r in owned] == sorted([first.id, second.id])
    assert [(r.title, r.author) for r in owned] == [
        (first_title, first_author),
        (second_title, second_author),
    ]
=== END AC books-list ===

=== AC books-delete ===
Intent: Deleting a book by id returns the removed id, and a later list no longer contains that book.

from persistence.testing import db_session

title = "Dune"
author = "Frank Herbert"
with db_session() as db:
    book = db.books.create(title=title, author=author)
    removed = db.books.delete(id=book.id)
    assert removed is not None
    assert removed.id == book.id
    remaining = db.books.list()
    assert all(r.id != book.id for r in remaining)
=== END AC books-delete ===

## User Acceptance

- None.

## Guardrails

- Acceptance asserts only rows the criterion created itself; it never asserts an absolute table count or a store-wide ordering.
- The store never has its rows reset or unrelated records deleted by acceptance.
