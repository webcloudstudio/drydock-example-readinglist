"""Reading List page: GET / serves the HTML page for adding, viewing, and removing books.

The handler reads the store in insertion order and renders the page template. The template
server-renders the current list so the page shows the books without script, and its embedded
script drives add, remove, and reload through the JSON book routes in ``app_server.books``.
Each request opens its own database handle and closes it before responding.
"""

from __future__ import annotations

from flask import Blueprint, render_template

from app_server.books import database_dsn
from persistence import open_database

screen_bp = Blueprint("screen", __name__, template_folder="templates")


@screen_bp.get("/")
def reading_list():
    """Return the Reading List page with every stored book, oldest first."""
    with open_database(database_dsn()) as db:
        rows = db.books.list()

    books = [{"id": row.id, "title": row.title, "author": row.author} for row in rows]
    return render_template("reading_list.html", books=books)
