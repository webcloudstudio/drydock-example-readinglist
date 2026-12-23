"""Book validation and book operations.

Services hold business rules and call ``db.books.<operation>(...)`` only. They do not import Flask.
"""

from __future__ import annotations

from typing import Any

__all__ = ["BookValidationError", "add_book", "list_books", "remove_book", "validate_book"]


class BookValidationError(ValueError):
    """A submitted book field is empty or whitespace-only. ``field`` names it."""

    def __init__(self, field: str) -> None:
        super().__init__(f"{field} is required")
        self.field = field


def validate_book(title: str | None, author: str | None) -> tuple[str, str]:
    """Return the stripped ``(title, author)``; raise ``BookValidationError`` for an empty field."""
    cleaned_title = (title or "").strip()
    cleaned_author = (author or "").strip()
    if not cleaned_title:
        raise BookValidationError("title")
    if not cleaned_author:
        raise BookValidationError("author")
    return cleaned_title, cleaned_author


def add_book(db: Any, title: str | None, author: str | None) -> Any:
    """Validate, then store one book and return the stored ``BookRecord``.

    Nothing is stored when validation fails.
    """
    cleaned_title, cleaned_author = validate_book(title, author)
    return db.books.create(title=cleaned_title, author=cleaned_author)


def list_books(db: Any) -> list[Any]:
    """Return every stored book in the order it was added (ascending id)."""
    return list(db.books.list())


def remove_book(db: Any, book_id: int) -> bool:
    """Delete the book whose id is ``book_id``; return whether a book was removed.

    Only the matching row is deleted; the remaining books keep their order and ids.
    """
    return db.books.delete(id=book_id) is not None
