"""HTTP routes for books. Handlers parse input, call services, and map results to responses only."""

from __future__ import annotations

from flask import Blueprint, current_app, redirect, render_template, request, url_for

from app_server import services
from app_server.services import BookValidationError
from persistence import open_database

__all__ = ["books_blueprint"]

books_blueprint = Blueprint("books", __name__, template_folder="templates")


def _open_store():
    # A store is opened per request: connections are never shared across request threads.
    return open_database(current_app.config["DATABASE_DSN"])


@books_blueprint.get("/books")
def list_books():
    with _open_store() as db:
        books = services.list_books(db)
    return render_template("books.html", books=books)


@books_blueprint.post("/books")
def add_book():
    title = request.form.get("title")
    author = request.form.get("author")
    try:
        with _open_store() as db:
            services.add_book(db, title, author)
    except BookValidationError as exc:
        return f"{exc.field} is required", 400
    return redirect(url_for("books.list_books"), code=303)


@books_blueprint.delete("/books/<int:book_id>")
def remove_book(book_id: int):
    with _open_store() as db:
        removed = services.remove_book(db, book_id)
    if not removed:
        return "book not found", 404
    return "", 204
