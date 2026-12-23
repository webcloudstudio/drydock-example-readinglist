"""Remove-book feature tests: DELETE /books/<id> returns 204 when removed, 404 when absent.

Every test acts through the HTTP client and reads state back through the persistence
interface. Rows a test creates are removed in teardown through ``db.books.delete``.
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


def _add(client, created, title="Neuromancer", author="William Gibson"):
    response = client.post("/books", json={"title": title, "author": author})
    assert response.status_code == 201
    body = response.get_json()
    created.append(body["id"])
    return body["id"]


def _delete(client, book_id):
    return client.delete(f"/books/{book_id}")


def _stored_ids(db):
    return [row.id for row in db.books.list()]


# --- Declared acceptance behavior (mirrors the FEATURE-RemoveBook.md acceptance checks) ----


def test_delete_existing_book_returns_204(web_client, store):
    _, created = store
    book_id = _add(web_client, created)
    assert _delete(web_client, book_id).status_code == 204


def test_delete_existing_book_returns_empty_body(web_client, store):
    _, created = store
    book_id = _add(web_client, created)
    assert _delete(web_client, book_id).data == b""


def test_removed_book_is_absent_from_list_on_next_read(web_client, store):
    _, created = store
    book_id = _add(web_client, created)
    _delete(web_client, book_id)
    ids = [book["id"] for book in web_client.get("/books").get_json()]
    assert book_id not in ids


def test_removed_book_is_absent_from_store(web_client, store):
    db, created = store
    book_id = _add(web_client, created)
    _delete(web_client, book_id)
    assert book_id not in _stored_ids(db)


def test_deleting_an_already_removed_book_returns_404_with_json_error(web_client, store):
    _, created = store
    book_id = _add(web_client, created)
    assert _delete(web_client, book_id).status_code == 204
    again = _delete(web_client, book_id)
    assert again.status_code == 404
    body = again.get_json()
    assert isinstance(body, dict)
    assert "error" in body


# --- Unknown and malformed ids ---------------------------------------------------------


def test_unknown_id_returns_404_with_json_error(web_client, store):
    response = _delete(web_client, 999_999_999)
    assert response.status_code == 404
    assert "error" in response.get_json()


@pytest.mark.parametrize("segment", ["abc", "-1", "1.5", "1e3", "%20"])
def test_malformed_id_returns_404_with_json_error(web_client, segment):
    response = web_client.delete(f"/books/{segment}")
    assert response.status_code == 404
    assert "error" in response.get_json()


def test_unknown_id_does_not_change_stored_books(web_client, store):
    db, created = store
    kept = _add(web_client, created, "Dune", "Frank Herbert")
    before = _stored_ids(db)
    assert _delete(web_client, 999_999_999).status_code == 404
    assert _stored_ids(db) == before
    assert kept in before


# --- Only the requested book is removed ------------------------------------------------


def test_delete_removes_only_the_requested_book(web_client, store):
    db, created = store
    first = _add(web_client, created, "Dune", "Frank Herbert")
    second = _add(web_client, created, "Emma", "Jane Austen")
    third = _add(web_client, created, "Solaris", "Stanislaw Lem")
    _delete(web_client, second)
    stored = _stored_ids(db)
    assert second not in stored
    assert first in stored
    assert third in stored


def test_removed_book_keeps_other_books_title_and_author(web_client, store):
    db, created = store
    kept = _add(web_client, created, "Dune", "Frank Herbert")
    gone = _add(web_client, created, "Emma", "Jane Austen")
    _delete(web_client, gone)
    listed = {book["id"]: book for book in web_client.get("/books").get_json()}
    assert listed[kept] == {"id": kept, "title": "Dune", "author": "Frank Herbert"}
    assert gone not in listed


# --- Ordering is preserved --------------------------------------------------------------


def test_removal_does_not_reorder_remaining_books(web_client, store):
    _, created = store
    first = _add(web_client, created, "First", "A")
    second = _add(web_client, created, "Second", "B")
    third = _add(web_client, created, "Third", "C")
    _delete(web_client, second)
    ids = [book["id"] for book in web_client.get("/books").get_json()]
    positions = [ids.index(first), ids.index(third)]
    assert positions == sorted(positions)
    assert ids.index(first) < ids.index(third)


# --- Boundaries ------------------------------------------------------------------------


def test_removing_the_only_book_leaves_its_listing_without_it(web_client, store):
    db, created = store
    before = set(_stored_ids(db))
    solo = _add(web_client, created, "Solo", "Only Author")
    _delete(web_client, solo)
    assert set(_stored_ids(db)) == before
    listed = [book["id"] for book in web_client.get("/books").get_json()]
    assert solo not in listed


def test_removing_many_books_removes_each_one(web_client, store):
    db, created = store
    ids = [_add(web_client, created, f"Title {n}", f"Author {n}") for n in range(5)]
    for book_id in ids:
        assert _delete(web_client, book_id).status_code == 204
    stored = set(_stored_ids(db))
    assert not stored.intersection(ids)


# --- Idempotence -----------------------------------------------------------------------


def test_second_delete_of_same_id_is_404_and_store_unchanged(web_client, store):
    db, created = store
    book_id = _add(web_client, created)
    _delete(web_client, book_id)
    after_first = _stored_ids(db)
    assert _delete(web_client, book_id).status_code == 404
    assert _stored_ids(db) == after_first


# --- Routing ---------------------------------------------------------------------------


def test_delete_on_collection_route_still_rejected_with_405(web_client, store):
    # DELETE is declared on /books/<id> only; the collection route keeps its 405.
    assert web_client.delete("/books").status_code == 405
