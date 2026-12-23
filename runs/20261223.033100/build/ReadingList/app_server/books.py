"""Book routes: add a book, list the books in insertion order, and remove a book by id.

The handler only reads the HTTP input and writes the HTTP output. Validation lives in
``app_server.validation`` and storage goes through the generated ``persistence`` package.
Each request opens its own database handle and closes it before responding, so no
connection is shared across request threads.
"""

from __future__ import annotations

import os
from dataclasses import asdict

from flask import Blueprint, jsonify, request

from app_server.validation import BookValidationError, validate_book
from persistence import open_database

books_bp = Blueprint("books", __name__)

DEFAULT_DATABASE_PATH = "data/app.db"


def database_dsn() -> str:
    """Return the store DSN: DATABASE_URL, else DATABASE_PATH, else data/app.db."""
    return (
        os.environ.get("DATABASE_URL")
        or os.environ.get("DATABASE_PATH")
        or DEFAULT_DATABASE_PATH
    )


def _text_field(payload: dict, name: str) -> str:
    """Return a submitted field as text; a missing or non-text value counts as empty."""
    value = payload.get(name)
    return value if isinstance(value, str) else ""


@books_bp.post("/books")
def add_book():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        payload = {}

    try:
        title, author = validate_book(
            _text_field(payload, "title"),
            _text_field(payload, "author"),
        )
    except BookValidationError as exc:
        return jsonify({"error": str(exc)}), 400

    with open_database(database_dsn()) as db:
        stored = db.books.create(title=title, author=author)

    return jsonify(asdict(stored)), 201


@books_bp.get("/books")
def list_books():
    """Return every stored book as a JSON list, in the store's ascending-id (insertion) order."""
    with open_database(database_dsn()) as db:
        rows = db.books.list()

    return jsonify([{"id": row.id, "title": row.title, "author": row.author} for row in rows]), 200


@books_bp.delete("/books/<book_id>")
def remove_book(book_id: str):
    """Remove a book by id: 204 with no body when removed, 404 with a JSON error when absent.

    The segment is read as text so a malformed id gets the same JSON 404 contract instead of
    Flask's HTML routing error.
    """
    if not book_id.isdecimal():
        return jsonify({"error": f"no book with id {book_id}"}), 404

    key = int(book_id)
    with open_database(database_dsn()) as db:
        removed = db.books.delete(id=key)

    if removed is None:
        return jsonify({"error": f"no book with id {key}"}), 404

    return "", 204
