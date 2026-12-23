"""List-books feature tests: GET /books returns stored books in insertion order.

Every test acts through the HTTP client, parses the JSON body, and compares it to rows read
back through the persistence interface. Rows created by a test are deleted in teardown through
``db.books.delete``.
"""

from types import SimpleNamespace

import pytest

import app_server.books as books_module
from app_server.books import database_dsn
from persistence import open_database


@pytest.fixture
def store():
    """Open the configured application store and track rows created during the test."""
    db = open_database(database_dsn())
    created: list[int] = []
    try:
        yield db, created
    finally:
        for book_id in created:
            db.books.delete(id=book_id)
        db.close()


def _add(client, created, title, author):
    response = client.post("/books", json={"title": title, "author": author})
    assert response.status_code == 201
    body = response.get_json()
    created.append(body["id"])
    return body


def _list(client):
    return client.get("/books")


# --- Declared acceptance behavior (mirrors the FEATURE-ListBooks.md acceptance checks) ----


def test_list_books_returns_200_with_a_json_list(web_client, store):
    response = _list(web_client)
    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


def test_list_books_returns_earlier_added_book_before_later_added_book(web_client, store):
    _, created = store
    first = _add(web_client, created, "First Title", "First Author")
    second = _add(web_client, created, "Second Title", "Second Author")
    ids = [book["id"] for book in _list(web_client).get_json()]
    assert first["id"] in ids
    assert second["id"] in ids
    assert ids.index(first["id"]) < ids.index(second["id"])


def test_list_books_ids_are_ascending(web_client, store):
    _, created = store
    _add(web_client, created, "First Title", "First Author")
    _add(web_client, created, "Second Title", "Second Author")
    ids = [book["id"] for book in _list(web_client).get_json()]
    assert ids == sorted(ids)


def test_list_books_ids_match_store_order(web_client, store):
    db, _ = store
    stored_ids = [row.id for row in db.books.list()]
    ids = [book["id"] for book in _list(web_client).get_json()]
    assert ids == stored_ids


# --- Body shape and content ------------------------------------------------------------


def test_each_listed_book_has_exactly_id_title_and_author(web_client, store):
    _, created = store
    _add(web_client, created, "Dune", "Frank Herbert")
    for book in _list(web_client).get_json():
        assert set(book) == {"id", "title", "author"}
        assert isinstance(book["id"], int)


def test_added_book_appears_in_list_with_its_title_and_author(web_client, store):
    _, created = store
    added = _add(web_client, created, "Dune", "Frank Herbert")
    listed = [book for book in _list(web_client).get_json() if book["id"] == added["id"]]
    assert listed == [{"id": added["id"], "title": "Dune", "author": "Frank Herbert"}]


def test_listed_books_match_stored_title_and_author(web_client, store):
    db, created = store
    _add(web_client, created, "Dune", "Frank Herbert")
    _add(web_client, created, "Emma", "Jane Austen")
    listed = {book["id"]: (book["title"], book["author"]) for book in _list(web_client).get_json()}
    for row in db.books.list():
        if row.id in created:
            assert listed[row.id] == (row.title, row.author)


# --- Boundaries ------------------------------------------------------------------------


def test_exactly_one_book_is_listed_as_a_single_item(web_client, store):
    db, created = store
    before = {row.id for row in db.books.list()}
    added = _add(web_client, created, "Solo", "Only Author")
    new_ids = [book["id"] for book in _list(web_client).get_json() if book["id"] not in before]
    assert new_ids == [added["id"]]


def test_many_books_are_all_listed_in_insertion_order(web_client, store):
    _, created = store
    added_ids = [_add(web_client, created, f"Title {n}", f"Author {n}")["id"] for n in range(5)]
    listed_ids = [book["id"] for book in _list(web_client).get_json()]
    positions = [listed_ids.index(book_id) for book_id in added_ids]
    assert positions == sorted(positions)


def test_listing_does_not_drop_or_duplicate_rows(web_client, store):
    db, created = store
    _add(web_client, created, "Dune", "Frank Herbert")
    _add(web_client, created, "Emma", "Jane Austen")
    listed_ids = [book["id"] for book in _list(web_client).get_json()]
    assert len(listed_ids) == len(set(listed_ids))
    assert listed_ids == [row.id for row in db.books.list()]


def test_empty_reading_list_returns_200_and_empty_json_list(web_client, monkeypatch):
    class EmptyDatabase:
        books = SimpleNamespace(list=lambda: [])

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

    monkeypatch.setattr(books_module, "open_database", lambda dsn: EmptyDatabase())
    response = _list(web_client)
    assert response.status_code == 200
    assert response.get_json() == []


def test_listing_is_idempotent(web_client, store):
    _, created = store
    _add(web_client, created, "Dune", "Frank Herbert")
    first = _list(web_client).get_json()
    second = _list(web_client).get_json()
    assert first == second


def test_list_books_does_not_change_stored_books(web_client, store):
    db, created = store
    _add(web_client, created, "Dune", "Frank Herbert")
    before = [(row.id, row.title, row.author) for row in db.books.list()]
    _list(web_client)
    after = [(row.id, row.title, row.author) for row in db.books.list()]
    assert after == before


def test_collection_route_rejects_undeclared_verb_with_405(web_client, store):
    # /books declares GET (list) and POST (add) only; DELETE is not a collection verb.
    response = web_client.delete("/books")
    assert response.status_code == 405
