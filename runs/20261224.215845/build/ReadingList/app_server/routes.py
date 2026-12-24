"""HTTP routes for books. Handlers only translate HTTP input and output; behavior lives in services."""

from __future__ import annotations

import re
from typing import Any

from flask import Blueprint, current_app, jsonify, request

from app_server import services

__all__ = ["books_blueprint"]

books_blueprint = Blueprint("books", __name__)

_DIGITS = re.compile(r"[0-9]+")


@books_blueprint.post("/books")
def create_book_route():
    payload: Any = request.get_json(silent=True)
    if not isinstance(payload, dict):
        payload = {}
    db = current_app.extensions["books_db"]
    try:
        row = services.create_book(db, title=payload.get("title"), author=payload.get("author"))
    except services.BookValidationError as exc:
        return jsonify({"error": exc.reason}), 400
    return jsonify({"id": row.id, "title": row.title, "author": row.author}), 201


@books_blueprint.get("/books")
def list_books_route():
    db = current_app.extensions["books_db"]
    rows = services.list_books(db)
    return jsonify([{"id": row.id, "title": row.title, "author": row.author} for row in rows]), 200


@books_blueprint.delete("/books/<book_id>")
def delete_book_route(book_id: str):
    # The path segment is text; anything that is not a plain run of ASCII digits matches no book.
    db = current_app.extensions["books_db"]
    if not _DIGITS.fullmatch(book_id):
        return jsonify({"error": "no book with that id"}), 404
    row = services.delete_book(db, id=int(book_id))
    if row is None:
        return jsonify({"error": "no book with that id"}), 404
    return "", 204
