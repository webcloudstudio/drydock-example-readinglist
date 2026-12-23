"""Automated tests for the four reading list behaviors, observed through the delivered routes.

Behaviors covered (BOOK-001 through BOOK-004):

- adding a book with a title and an author (``POST /books``)
- listing books in the order they were added (``GET /books``)
- removing a book (``DELETE /books/{id}``)
- rejecting an empty title or author (``POST /books``)

Each test creates the books it asserts on, tags them with a unique marker, and removes exactly those
rows afterwards. No test relies on an absolute row count or on store-wide ordering. Every oracle is a
status code or a row read back from the store through the public interface.
"""

import uuid

import pytest

from app_server import testing
from persistence.testing import committed_session


@pytest.fixture
def web_client():
    """The published test client for a fresh application."""
    return testing.web_client()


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
    """Return every stored row carrying ``tag``, read back in store order."""
    with committed_session() as db:
        return [row for row in db.books.list() if tag in row.title or tag in row.author]


def _stored_ids_with(tag: str) -> list[int]:
    return [row.id for row in _stored_with(tag)]


# --- adding a book ---------------------------------------------------------------------------


def test_add_book_post_answers_303_redirect_to_list(web_client, marker):
    response = web_client.post("/books", data={"title": f"Title {marker}", "author": "Author"})
    assert response.status_code == 303
    assert response.location.endswith("/books")


def test_add_book_stores_title_and_author_as_submitted(web_client, marker):
    web_client.post("/books", data={"title": f"Title {marker}", "author": f"Author {marker}"})
    stored = _stored_with(marker)
    assert [(row.title, row.author) for row in stored] == [
        (f"Title {marker}", f"Author {marker}")
    ]


def test_added_book_is_shown_on_list_page(web_client, marker):
    web_client.post("/books", data={"title": f"Title {marker}", "author": f"Author {marker}"})
    listing = web_client.get("/books")
    assert listing.status_code == 200
    body = listing.get_data(as_text=True)
    assert f"Title {marker}" in body
    assert f"Author {marker}" in body


# --- listing books in the order added ---------------------------------------------------------


def test_list_returns_books_in_the_order_they_were_added(web_client, marker):
    web_client.post("/books", data={"title": f"First {marker}", "author": "A"})
    web_client.post("/books", data={"title": f"Second {marker}", "author": "B"})
    web_client.post("/books", data={"title": f"Third {marker}", "author": "C"})
    stored = _stored_with(marker)
    assert [row.title for row in stored] == [
        f"First {marker}",
        f"Second {marker}",
        f"Third {marker}",
    ]


def test_list_page_shows_earlier_added_book_before_later_one(web_client, marker):
    web_client.post("/books", data={"title": f"Earlier {marker}", "author": "A"})
    web_client.post("/books", data={"title": f"Later {marker}", "author": "B"})
    listing = web_client.get("/books")
    assert listing.status_code == 200
    body = listing.get_data(as_text=True)
    assert body.index(f"Earlier {marker}") < body.index(f"Later {marker}")


def test_list_page_answers_200_with_no_books_added_by_this_test(web_client, marker):
    listing = web_client.get("/books")
    assert listing.status_code == 200
    assert _stored_ids_with(marker) == []


# --- removing a book --------------------------------------------------------------------------


def test_remove_book_answers_204(web_client, marker):
    web_client.post("/books", data={"title": f"Title {marker}", "author": "Author"})
    row = _stored_with(marker)[0]
    response = web_client.delete(f"/books/{row.id}")
    assert response.status_code == 204


def test_removed_book_is_no_longer_stored(web_client, marker):
    web_client.post("/books", data={"title": f"Title {marker}", "author": "Author"})
    row = _stored_with(marker)[0]
    assert web_client.delete(f"/books/{row.id}").status_code == 204
    assert _stored_ids_with(marker) == []


def test_remove_leaves_other_books_in_order(web_client, marker):
    web_client.post("/books", data={"title": f"Keep One {marker}", "author": "A"})
    web_client.post("/books", data={"title": f"Drop {marker}", "author": "B"})
    web_client.post("/books", data={"title": f"Keep Two {marker}", "author": "C"})
    ids = _stored_ids_with(marker)
    dropped = _stored_with(marker)[1]
    assert web_client.delete(f"/books/{dropped.id}").status_code == 204
    assert _stored_ids_with(marker) == [ids[0], ids[2]]


def test_remove_unknown_book_answers_404(web_client, marker):
    web_client.post("/books", data={"title": f"Title {marker}", "author": "Author"})
    row = _stored_with(marker)[0]
    response = web_client.delete(f"/books/{row.id + 1_000_000}")
    assert response.status_code == 404
    assert _stored_ids_with(marker) == [row.id]


# --- rejecting empty fields -------------------------------------------------------------------


@pytest.mark.parametrize("title", ["", "   "])
def test_empty_title_is_rejected_with_400(web_client, marker, title):
    response = web_client.post("/books", data={"title": title, "author": f"Author {marker}"})
    assert response.status_code == 400


@pytest.mark.parametrize("author", ["", "   "])
def test_empty_author_is_rejected_with_400(web_client, marker, author):
    response = web_client.post("/books", data={"title": f"Title {marker}", "author": author})
    assert response.status_code == 400


def test_rejected_empty_title_stores_nothing(web_client, marker):
    web_client.post("/books", data={"title": "", "author": f"Author {marker}"})
    assert _stored_ids_with(marker) == []


def test_rejected_empty_author_stores_nothing(web_client, marker):
    web_client.post("/books", data={"title": f"Title {marker}", "author": ""})
    assert _stored_ids_with(marker) == []
