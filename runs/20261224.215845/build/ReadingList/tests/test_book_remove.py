"""Book remove: DELETE /books/{id} removes a book through db.books.delete and omits it from later reads."""

import pytest

from app_server.services import delete_book
from app_server.testing import web_client
from persistence.schema import BooksDeleteOutput
from persistence.testing import committed_session, db_session


@pytest.fixture
def created_ids():
    """Collect ids created through the route and delete any still present afterwards."""
    ids: list[int] = []
    yield ids
    with committed_session() as db:
        for book_id in ids:
            db.books.delete(id=book_id)


def _post(client, title, author):
    return client.post("/books", json={"title": title, "author": author})


def _create(client, created_ids, title, author="Remove Author"):
    book_id = _post(client, title, author).get_json()["id"]
    created_ids.append(book_id)
    return book_id


def _ids_in_list(client):
    return [item["id"] for item in client.get("/books").get_json()]


def _stored_ids():
    with committed_session() as db:
        return [row.id for row in db.books.list()]


# --- route: success ---------------------------------------------------------


def test_delete_existing_book_returns_204(created_ids):
    client = web_client()
    book_id = _create(client, created_ids, "Remove Status Title")
    response = client.delete(f"/books/{book_id}")
    assert response.status_code == 204


def test_delete_existing_book_returns_empty_body(created_ids):
    client = web_client()
    book_id = _create(client, created_ids, "Remove Body Title")
    response = client.delete(f"/books/{book_id}")
    assert response.data == b""


def test_deleted_book_is_absent_from_next_list_read(created_ids):
    client = web_client()
    book_id = _create(client, created_ids, "Remove Absent Title")
    client.delete(f"/books/{book_id}")
    assert book_id not in _ids_in_list(client)


def test_deleted_book_is_absent_from_store(created_ids):
    client = web_client()
    book_id = _create(client, created_ids, "Remove Store Title")
    client.delete(f"/books/{book_id}")
    assert book_id not in _stored_ids()


def test_delete_removes_only_the_named_book(created_ids):
    client = web_client()
    keep_first = _create(client, created_ids, "Keep First")
    target = _create(client, created_ids, "Remove Target")
    keep_second = _create(client, created_ids, "Keep Second")
    client.delete(f"/books/{target}")
    ids = _ids_in_list(client)
    assert keep_first in ids
    assert keep_second in ids
    assert target not in ids


def test_remaining_books_keep_insertion_order_after_a_removal(created_ids):
    client = web_client()
    first = _create(client, created_ids, "Order Remain First")
    middle = _create(client, created_ids, "Order Remove Middle")
    last = _create(client, created_ids, "Order Remain Last")
    client.delete(f"/books/{middle}")
    ids = _ids_in_list(client)
    assert ids.index(first) < ids.index(last)


def test_removed_book_is_not_returned_by_a_later_list_read_after_repeat_reads(created_ids):
    client = web_client()
    book_id = _create(client, created_ids, "Remove Repeat Reads")
    client.delete(f"/books/{book_id}")
    assert book_id not in _ids_in_list(client)
    assert book_id not in _ids_in_list(client)


# --- route: missing id is never success ------------------------------------


def test_repeat_delete_returns_404(created_ids):
    client = web_client()
    book_id = _create(client, created_ids, "Remove Twice")
    client.delete(f"/books/{book_id}")
    response = client.delete(f"/books/{book_id}")
    assert response.status_code == 404


def test_repeat_delete_body_has_non_empty_error_string(created_ids):
    client = web_client()
    book_id = _create(client, created_ids, "Remove Twice Body")
    client.delete(f"/books/{book_id}")
    body = client.delete(f"/books/{book_id}").get_json()
    assert set(body) == {"error"}
    assert isinstance(body["error"], str)
    assert body["error"] != ""


def test_delete_of_unknown_id_returns_404(created_ids):
    client = web_client()
    unused = _create(client, created_ids, "Remove Unknown Neighbour")
    unknown = unused + 1_000_000
    response = client.delete(f"/books/{unknown}")
    assert response.status_code == 404


def test_delete_of_unknown_id_body_has_error_field():
    body = web_client().delete("/books/999999999").get_json()
    assert isinstance(body["error"], str)
    assert body["error"] != ""


def test_delete_with_non_numeric_id_returns_404_json():
    response = web_client().delete("/books/not-a-number")
    assert response.status_code == 404
    body = response.get_json()
    assert isinstance(body["error"], str)
    assert body["error"] != ""


def test_delete_with_zero_id_returns_404():
    assert web_client().delete("/books/0").status_code == 404


def test_delete_with_signed_id_returns_404():
    assert web_client().delete("/books/-1").status_code == 404


# --- service: delete_book ---------------------------------------------------


def test_delete_book_service_returns_removed_id():
    with db_session() as db:
        row = db.books.create(title="Service Remove Title", author="Service Remove Author")
        removed = delete_book(db, id=row.id)
        assert isinstance(removed, BooksDeleteOutput)
        assert removed.id == row.id


def test_delete_book_service_returns_none_for_missing_id():
    with db_session() as db:
        row = db.books.create(title="Service Missing Title", author="Service Missing Author")
        delete_book(db, id=row.id)
        assert delete_book(db, id=row.id) is None


def test_delete_book_service_removed_row_is_not_listed():
    with db_session() as db:
        row = db.books.create(title="Service Gone Title", author="Service Gone Author")
        delete_book(db, id=row.id)
        assert row.id not in [r.id for r in db.books.list()]
