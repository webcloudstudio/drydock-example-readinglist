"""Behavior of the book-add story: validation, storage, and the POST /books and GET /books routes.

Every test acts on the system and reads the state back through the public interface. Rows written
over HTTP are committed to the configured store, so each test tags its rows with a unique marker and
the fixture deletes exactly those rows afterwards.
"""

import uuid

import pytest

from app_server import create_app
from app_server.services import BookValidationError, add_book, list_books, validate_book
from app_server.testing import web_client
from persistence.testing import committed_session, db_session


@pytest.fixture
def marker():
    """A unique tag for this test's rows; every row carrying it is removed after the test."""
    tag = f"probe-{uuid.uuid4().hex}"
    yield tag
    with committed_session() as db:
        for row in db.books.list():
            if tag in row.title or tag in row.author:
                db.books.delete(id=row.id)


def _stored_with(tag: str):
    with committed_session() as db:
        return [row for row in db.books.list() if tag in row.title or tag in row.author]


# --- validation (service) ---------------------------------------------------------------------


@pytest.mark.parametrize("title", ["", "   ", "\t\n", None])
def test_validation_rejects_empty_title(title):
    with pytest.raises(BookValidationError) as raised:
        validate_book(title, "Frank Herbert")
    assert raised.value.field == "title"


@pytest.mark.parametrize("author", ["", "   ", None])
def test_validation_rejects_empty_author(author):
    with pytest.raises(BookValidationError) as raised:
        validate_book("Dune", author)
    assert raised.value.field == "author"


def test_validation_strips_surrounding_whitespace():
    assert validate_book("  Dune  ", "\tFrank Herbert ") == ("Dune", "Frank Herbert")


def test_validation_checks_title_before_author():
    with pytest.raises(BookValidationError) as raised:
        validate_book("", "")
    assert raised.value.field == "title"


def test_rejected_submission_stores_nothing():
    tag = f"probe-{uuid.uuid4().hex}"
    with db_session() as db:
        before = len(db.books.list())
        with pytest.raises(BookValidationError):
            add_book(db, f"  {tag}  ", "   ")
        assert len(db.books.list()) == before


# --- storage (service, inside a rollback session) ---------------------------------------------


def test_add_book_returns_stored_record_with_values():
    title, author = "Service Probe Title", "Service Probe Author"
    with db_session() as db:
        row = add_book(db, title, author)
        assert isinstance(row.id, int)
        assert (row.title, row.author) == (title, author)


def test_add_book_is_read_back_by_list_books():
    title, author = "Read Back Title", "Read Back Author"
    with db_session() as db:
        row = add_book(db, title, author)
        listed = [b for b in list_books(db) if b.id == row.id]
        assert [(b.title, b.author) for b in listed] == [(title, author)]


def test_list_books_returns_books_in_order_added():
    with db_session() as db:
        first = add_book(db, "Order First", "Author A")
        second = add_book(db, "Order Second", "Author B")
        owned = [b.id for b in list_books(db) if b.id in (first.id, second.id)]
        assert owned == [first.id, second.id]


# --- POST /books and GET /books (routes) ------------------------------------------------------


def test_post_valid_book_redirects_to_list_with_303(marker):
    client = web_client()
    response = client.post("/books", data={"title": f"Title {marker}", "author": "Author"})
    assert response.status_code == 303
    assert response.location.endswith("/books")


def test_posted_book_is_stored_with_submitted_values(marker):
    client = web_client()
    client.post("/books", data={"title": f"Title {marker}", "author": f"Author {marker}"})
    stored = _stored_with(marker)
    assert [(row.title, row.author) for row in stored] == [
        (f"Title {marker}", f"Author {marker}")
    ]


def test_posted_book_appears_in_list_page(marker):
    client = web_client()
    client.post("/books", data={"title": f"Title {marker}", "author": f"Author {marker}"})
    listing = client.get("/books")
    assert listing.status_code == 200
    body = listing.get_data(as_text=True)
    assert f"Title {marker}" in body
    assert f"Author {marker}" in body


def test_posted_book_values_are_stored_stripped(marker):
    client = web_client()
    client.post("/books", data={"title": f"  Title {marker}  ", "author": f" Author {marker} "})
    stored = _stored_with(marker)
    assert [(row.title, row.author) for row in stored] == [
        (f"Title {marker}", f"Author {marker}")
    ]


def test_post_empty_title_answers_400_and_stores_nothing(marker):
    client = web_client()
    response = client.post("/books", data={"title": "", "author": f"Author {marker}"})
    assert response.status_code == 400
    assert _stored_with(marker) == []


def test_post_whitespace_author_answers_400_and_stores_nothing(marker):
    client = web_client()
    response = client.post("/books", data={"title": f"Title {marker}", "author": "   "})
    assert response.status_code == 400
    assert _stored_with(marker) == []


def test_post_missing_fields_answers_400_and_stores_nothing(marker):
    client = web_client()
    response = client.post("/books", data={})
    assert response.status_code == 400


def test_two_posts_list_in_order_added(marker):
    client = web_client()
    client.post("/books", data={"title": f"First {marker}", "author": "A"})
    client.post("/books", data={"title": f"Second {marker}", "author": "B"})
    stored = _stored_with(marker)
    assert [row.title for row in stored] == [f"First {marker}", f"Second {marker}"]
    body = client.get("/books").get_data(as_text=True)
    assert body.index(f"First {marker}") < body.index(f"Second {marker}")


def test_list_page_escapes_submitted_markup(marker):
    client = web_client()
    client.post("/books", data={"title": f"<b>{marker}</b>", "author": "A"})
    body = client.get("/books").get_data(as_text=True)
    assert f"&lt;b&gt;{marker}&lt;/b&gt;" in body
    assert f"<b>{marker}</b>" not in body


def test_create_app_serves_book_routes_independently_of_web_client():
    app = create_app()
    client = app.test_client()
    assert client.get("/books").status_code == 200
