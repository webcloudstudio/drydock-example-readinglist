"""Book rules and operations. Calls ``db.books.*`` only; no Flask dependency."""

from __future__ import annotations

from typing import Any

from persistence import Database
from persistence.schema import BookRow, BooksDeleteOutput

__all__ = ["BookValidationError", "create_book", "delete_book", "list_books", "validate_book"]


class BookValidationError(ValueError):
    """A submission was rejected. ``reason`` is the prose the reader sees; the submission is not stored."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


def validate_book(title: Any, author: Any) -> None:
    """Reject a submission whose title or author is missing, not a string, or empty after trimming.

    Values are checked only; they are never modified here.
    """
    for field, value in (("title", title), ("author", author)):
        if value is None:
            raise BookValidationError(f"{field} is required")
        if not isinstance(value, str):
            raise BookValidationError(f"{field} must be a string")
        if not value.strip():
            raise BookValidationError(f"{field} must not be empty")


def create_book(db: Database, *, title: Any, author: Any) -> BookRow:
    """Validate the submission, then store it exactly as submitted and return the stored row.

    A rejected submission raises ``BookValidationError`` before ``db.books.create`` is called.
    """
    validate_book(title, author)
    return db.books.create(title=title, author=author)


def list_books(db: Database) -> list[BookRow]:
    """Return every stored book in the order the store lists them (ascending ``id``, insertion order)."""
    return list(db.books.list())


def delete_book(db: Database, *, id: int) -> BooksDeleteOutput | None:
    """Remove the book with ``id``. Return its id as removed, or ``None`` when no book has that id.

    A missing id (including a repeat delete of an already removed book) is reported as ``None``,
    never as success.
    """
    return db.books.delete(id=id)
