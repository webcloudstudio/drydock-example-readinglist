"""Book validation: POST /books rejects an empty or whitespace-only title or author, stores nothing, and reports why."""

import pytest

from app_server.services import BookValidationError, create_book, validate_book
from app_server.testing import web_client
from persistence.testing import committed_session, db_session


@pytest.fixture
def created_ids():
    """Collect ids created through the route and delete exactly those rows afterwards."""
    ids: list[int] = []
    yield ids
    with committed_session() as db:
        for book_id in ids:
            db.books.delete(id=book_id)


def _post(client, payload):
    return client.post("/books", json=payload)


def _stored_count():
    with committed_session() as db:
        return len(db.books.list())


# --- route: rejected submissions ----------------------------------------------


def test_empty_title_returns_400(created_ids):
    response = _post(web_client(), {"title": "", "author": "Some Author"})
    assert response.status_code == 400


def test_empty_title_body_has_non_empty_error_string():
    body = _post(web_client(), {"title": "", "author": "Some Author"}).get_json()
    assert isinstance(body["error"], str)
    assert body["error"] != ""


def test_empty_author_returns_400():
    response = _post(web_client(), {"title": "Some Title", "author": ""})
    assert response.status_code == 400


def test_empty_author_body_has_non_empty_error_string():
    body = _post(web_client(), {"title": "Some Title", "author": ""}).get_json()
    assert isinstance(body["error"], str)
    assert body["error"] != ""


def test_whitespace_only_title_is_rejected():
    response = _post(web_client(), {"title": "   \t ", "author": "Some Author"})
    assert response.status_code == 400
    assert response.get_json()["error"] != ""


def test_whitespace_only_author_is_rejected():
    response = _post(web_client(), {"title": "Some Title", "author": "   "})
    assert response.status_code == 400
    assert response.get_json()["error"] != ""


def test_missing_title_key_is_rejected():
    response = _post(web_client(), {"author": "Some Author"})
    assert response.status_code == 400
    assert response.get_json()["error"] != ""


def test_missing_author_key_is_rejected():
    response = _post(web_client(), {"title": "Some Title"})
    assert response.status_code == 400
    assert response.get_json()["error"] != ""


def test_non_object_body_is_rejected():
    response = web_client().post("/books", data="not json", content_type="text/plain")
    assert response.status_code == 400


def test_non_string_title_is_rejected():
    response = _post(web_client(), {"title": 42, "author": "Some Author"})
    assert response.status_code == 400


def test_rejected_submission_is_not_stored():
    before = _stored_count()
    _post(web_client(), {"title": "", "author": "Some Author"})
    _post(web_client(), {"title": "Some Title", "author": "   "})
    assert _stored_count() == before


# --- route: valid submissions still accepted ----------------------------------


def test_valid_submission_still_returns_201(created_ids):
    response = _post(web_client(), {"title": "Valid Title", "author": "Valid Author"})
    created_ids.append(response.get_json()["id"])
    assert response.status_code == 201


def test_title_with_surrounding_spaces_is_accepted_and_stored_as_submitted(created_ids):
    response = _post(web_client(), {"title": "  Padded Title  ", "author": "Padded Author"})
    assert response.status_code == 201
    body = response.get_json()
    created_ids.append(body["id"])
    assert body["title"] == "  Padded Title  "


# --- service: validate_book ---------------------------------------------------


def test_validate_book_accepts_non_empty_values():
    assert validate_book("Title", "Author") is None


def test_validate_book_reports_empty_title_reason():
    with pytest.raises(BookValidationError) as excinfo:
        validate_book("", "Author")
    assert excinfo.value.reason != ""


def test_validate_book_reports_empty_author_reason():
    with pytest.raises(BookValidationError) as excinfo:
        validate_book("Title", "")
    assert excinfo.value.reason != ""


def test_validate_book_checks_title_before_author():
    with pytest.raises(BookValidationError) as excinfo:
        validate_book("", "")
    assert "title" in excinfo.value.reason


def test_validate_book_error_is_a_value_error():
    with pytest.raises(ValueError):
        validate_book(" ", "Author")


# --- service: create_book does not reach the store when rejecting -------------


def test_create_book_service_rejects_empty_title_without_storing():
    with db_session() as db:
        before = len(db.books.list())
        with pytest.raises(BookValidationError):
            create_book(db, title="", author="Author")
        assert len(db.books.list()) == before


def test_create_book_service_rejects_whitespace_author_without_storing():
    with db_session() as db:
        before = len(db.books.list())
        with pytest.raises(BookValidationError):
            create_book(db, title="Title", author="  \n ")
        assert len(db.books.list()) == before
