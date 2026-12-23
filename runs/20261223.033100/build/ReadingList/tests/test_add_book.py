"""Add-book feature tests: POST /books stores a book, returns 201, or rejects with 400.

Every test acts through the HTTP client and reads state back through the persistence
interface. Rows created by a test are deleted in teardown through ``db.books.delete``.
"""

import pytest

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


def _post(client, payload):
    return client.post("/books", json=payload)


def _record(created, response):
    body = response.get_json()
    if response.status_code == 201:
        created.append(body["id"])
    return body


def _ids(db):
    return [row.id for row in db.books.list()]


def _find(db, book_id):
    return [row for row in db.books.list() if row.id == book_id]


# --- Declared acceptance behavior (mirrors the FEATURE-AddBook.md acceptance checks) -----


def test_post_valid_book_returns_201_with_stored_book(web_client, store):
    _, created = store
    response = _post(web_client, {"title": "Dune", "author": "Frank Herbert"})
    assert response.status_code == 201
    body = _record(created, response)
    assert body["title"] == "Dune"
    assert body["author"] == "Frank Herbert"


def test_stored_book_reads_back_with_submitted_title_and_author(web_client, store):
    db, created = store
    body = _record(created, _post(web_client, {"title": "Dune", "author": "Frank Herbert"}))
    stored = _find(db, body["id"])
    assert len(stored) == 1
    assert stored[0].title == "Dune"
    assert stored[0].author == "Frank Herbert"


def test_padded_title_and_author_are_returned_trimmed(web_client, store):
    _, created = store
    response = _post(web_client, {"title": "  Dune  ", "author": "  Frank Herbert  "})
    assert response.status_code == 201
    body = _record(created, response)
    assert body["title"] == "Dune"
    assert body["author"] == "Frank Herbert"


def test_padded_title_and_author_are_stored_trimmed(web_client, store):
    db, created = store
    body = _record(created, _post(web_client, {"title": "  Dune  ", "author": "  Frank Herbert  "}))
    stored = _find(db, body["id"])
    assert stored[0].title == "Dune"
    assert stored[0].author == "Frank Herbert"


def test_empty_title_returns_400_naming_title(web_client, store):
    response = _post(web_client, {"title": "", "author": "Frank Herbert"})
    assert response.status_code == 400
    body = response.get_json()
    assert "error" in body
    assert "title" in body["error"]


def test_empty_author_returns_400_naming_author(web_client, store):
    response = _post(web_client, {"title": "Dune", "author": ""})
    assert response.status_code == 400
    body = response.get_json()
    assert "error" in body
    assert "author" in body["error"]


def test_whitespace_only_title_returns_400_naming_title(web_client, store):
    response = _post(web_client, {"title": "   ", "author": "Frank Herbert"})
    assert response.status_code == 400
    assert "title" in response.get_json()["error"]


def test_rejected_empty_title_stores_no_book(web_client, store):
    db, _ = store
    before = set(_ids(db))
    _post(web_client, {"title": "", "author": "Frank Herbert"})
    assert set(_ids(db)) == before


def test_rejected_empty_author_stores_no_book(web_client, store):
    db, _ = store
    before = set(_ids(db))
    _post(web_client, {"title": "Dune", "author": ""})
    assert set(_ids(db)) == before


def test_rejected_whitespace_only_title_stores_no_book(web_client, store):
    db, _ = store
    before = set(_ids(db))
    _post(web_client, {"title": "   ", "author": "Frank Herbert"})
    assert set(_ids(db)) == before


# --- Boundaries and malformed input ----------------------------------------------------


def test_missing_title_key_returns_400_naming_title(web_client, store):
    response = _post(web_client, {"author": "Frank Herbert"})
    assert response.status_code == 400
    assert "title" in response.get_json()["error"]


def test_missing_author_key_returns_400_naming_author(web_client, store):
    response = _post(web_client, {"title": "Dune"})
    assert response.status_code == 400
    assert "author" in response.get_json()["error"]


def test_non_text_title_returns_400_naming_title(web_client, store):
    response = _post(web_client, {"title": 42, "author": "Frank Herbert"})
    assert response.status_code == 400
    assert "title" in response.get_json()["error"]


def test_non_json_body_returns_400_and_stores_nothing(web_client, store):
    db, _ = store
    before = set(_ids(db))
    response = web_client.post("/books", data="not json", content_type="text/plain")
    assert response.status_code == 400
    assert "error" in response.get_json()
    assert set(_ids(db)) == before


def test_single_character_title_and_author_are_accepted(web_client, store):
    _, created = store
    response = _post(web_client, {"title": "A", "author": "B"})
    assert response.status_code == 201
    body = _record(created, response)
    assert (body["title"], body["author"]) == ("A", "B")


def test_inner_whitespace_is_kept_in_stored_book(web_client, store):
    db, created = store
    body = _record(created, _post(web_client, {"title": " The  Left Hand ", "author": "Ursula K. Le Guin"}))
    assert _find(db, body["id"])[0].title == "The  Left Hand"


# --- Identity and ordering -------------------------------------------------------------


def test_response_id_is_an_integer(web_client, store):
    _, created = store
    body = _record(created, _post(web_client, {"title": "Dune", "author": "Frank Herbert"}))
    assert isinstance(body["id"], int)


def test_each_added_book_gets_a_distinct_id(web_client, store):
    _, created = store
    first = _record(created, _post(web_client, {"title": "Dune", "author": "Frank Herbert"}))
    second = _record(created, _post(web_client, {"title": "Dune", "author": "Frank Herbert"}))
    assert first["id"] != second["id"]


def test_books_are_listed_in_the_order_they_were_added(web_client, store):
    db, created = store
    first = _record(created, _post(web_client, {"title": "First Book", "author": "A"}))
    second = _record(created, _post(web_client, {"title": "Second Book", "author": "B"}))
    listed = [row.id for row in db.books.list() if row.id in (first["id"], second["id"])]
    assert listed == [first["id"], second["id"]]


# --- Database URL resolution -----------------------------------------------------------


def test_dsn_prefers_database_url(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite:///url.db")
    monkeypatch.setenv("DATABASE_PATH", "path.db")
    assert database_dsn() == "sqlite:///url.db"


def test_dsn_falls_back_to_database_path(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setenv("DATABASE_PATH", "path.db")
    assert database_dsn() == "path.db"


def test_dsn_defaults_to_data_app_db(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.delenv("DATABASE_PATH", raising=False)
    assert database_dsn() == "data/app.db"
