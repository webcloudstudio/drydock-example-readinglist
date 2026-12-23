"""Behavior of the book-remove story: removal by id, the DELETE /books/{id} route, and the list.

Every test acts on the system and reads the state back through the public interface. Route tests
write committed rows (the route opens its own connection), so each test tags its rows with a unique
marker and the fixture deletes exactly those rows afterwards.
"""

import uuid

import pytest

from app_server.services import remove_book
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


def _create_committed(tag: str, title_suffix: str):
    with committed_session() as db:
        return db.books.create(title=f"{title_suffix} {tag}", author=f"Author {tag}")


def _stored_ids_with(tag: str) -> list[int]:
    with committed_session() as db:
        return [row.id for row in db.books.list() if tag in row.title or tag in row.author]


# --- removal (service, inside a rollback session) ---------------------------------------------


def test_remove_book_returns_true_and_row_is_gone():
    with db_session() as db:
        row = db.books.create(title="Service Remove Title", author="Service Remove Author")
        assert remove_book(db, row.id) is True
        assert all(r.id != row.id for r in db.books.list())


def test_remove_book_unknown_id_returns_false():
    with db_session() as db:
        row = db.books.create(title="Unknown Id Title", author="Unknown Id Author")
        assert remove_book(db, row.id + 1_000_000) is False


def test_remove_book_twice_second_call_returns_false():
    with db_session() as db:
        row = db.books.create(title="Twice Title", author="Twice Author")
        assert remove_book(db, row.id) is True
        assert remove_book(db, row.id) is False


def test_remove_book_leaves_other_books_untouched():
    with db_session() as db:
        keep = db.books.create(title="Keep Untouched", author="Keep Author")
        gone = db.books.create(title="Remove Untouched", author="Remove Author")
        assert remove_book(db, gone.id) is True
        remaining = {(r.id, r.title, r.author) for r in db.books.list()}
        assert (keep.id, "Keep Untouched", "Keep Author") in remaining
        assert all(r.id != gone.id for r in db.books.list())


def test_remove_middle_book_keeps_order_of_remaining_books():
    with db_session() as db:
        first = db.books.create(title="Order First", author="A")
        middle = db.books.create(title="Order Middle", author="B")
        last = db.books.create(title="Order Last", author="C")
        assert remove_book(db, middle.id) is True
        owned = [r.id for r in db.books.list() if r.id in (first.id, middle.id, last.id)]
        assert owned == [first.id, last.id]


# --- DELETE /books/{id} (routes) --------------------------------------------------------------


def test_delete_existing_book_answers_204(marker):
    row = _create_committed(marker, "Title")
    response = web_client().delete(f"/books/{row.id}")
    assert response.status_code == 204


def test_delete_existing_book_has_empty_body(marker):
    row = _create_committed(marker, "Title")
    response = web_client().delete(f"/books/{row.id}")
    assert response.get_data(as_text=True) == ""


def test_deleted_book_is_no_longer_stored(marker):
    row = _create_committed(marker, "Title")
    web_client().delete(f"/books/{row.id}")
    assert _stored_ids_with(marker) == []


def test_deleted_book_no_longer_appears_in_list_page(marker):
    title = f"Vanishing {marker}"
    with committed_session() as db:
        row = db.books.create(title=title, author=f"Author {marker}")
    client = web_client()
    assert title in client.get("/books").get_data(as_text=True)
    assert client.delete(f"/books/{row.id}").status_code == 204
    listing = client.get("/books")
    assert listing.status_code == 200
    assert title not in listing.get_data(as_text=True)


def test_delete_same_book_twice_answers_404_second_time(marker):
    row = _create_committed(marker, "Title")
    client = web_client()
    assert client.delete(f"/books/{row.id}").status_code == 204
    assert client.delete(f"/books/{row.id}").status_code == 404


def test_repeat_delete_leaves_list_unchanged(marker):
    only = _create_committed(marker, "Only")
    doomed = _create_committed(marker, "Doomed")
    client = web_client()
    assert client.delete(f"/books/{doomed.id}").status_code == 204
    ids_after_first = _stored_ids_with(marker)
    assert client.delete(f"/books/{doomed.id}").status_code == 404
    assert _stored_ids_with(marker) == ids_after_first == [only.id]


def test_delete_unknown_id_answers_404_and_stores_nothing_new(marker):
    row = _create_committed(marker, "Title")
    response = web_client().delete(f"/books/{row.id + 1_000_000}")
    assert response.status_code == 404
    assert _stored_ids_with(marker) == [row.id]


def test_delete_unknown_id_error_body_is_plain_text_without_traceback(marker):
    response = web_client().delete("/books/999999999")
    body = response.get_data(as_text=True)
    assert response.status_code == 404
    assert "Traceback" not in body


def test_delete_non_integer_id_answers_404():
    assert web_client().delete("/books/not-a-number").status_code == 404


def test_delete_removes_only_the_named_book(marker):
    keep = _create_committed(marker, "Keep")
    gone = _create_committed(marker, "Gone")
    assert web_client().delete(f"/books/{gone.id}").status_code == 204
    assert _stored_ids_with(marker) == [keep.id]


def test_delete_middle_book_keeps_remaining_order_in_list(marker):
    first = _create_committed(marker, "First")
    middle = _create_committed(marker, "Middle")
    last = _create_committed(marker, "Last")
    client = web_client()
    assert client.delete(f"/books/{middle.id}").status_code == 204
    assert _stored_ids_with(marker) == [first.id, last.id]
    body = client.get("/books").get_data(as_text=True)
    assert f"Middle {marker}" not in body
    assert body.index(f"First {marker}") < body.index(f"Last {marker}")
