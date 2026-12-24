"""Book list: GET /books returns stored books as a JSON array in the order they were added."""

import pytest

from app_server.services import list_books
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


def _post(client, title, author):
    return client.post("/books", json={"title": title, "author": author})


def _get_list(client):
    response = client.get("/books")
    return response, response.get_json()


# --- route: status and shape --------------------------------------------------


def test_get_books_returns_200():
    response, _ = _get_list(web_client())
    assert response.status_code == 200


def test_get_books_body_is_a_json_array():
    _, body = _get_list(web_client())
    assert isinstance(body, list)


def test_get_books_items_have_exactly_id_title_and_author(created_ids):
    client = web_client()
    created = _post(client, "Shape List Title", "Shape List Author").get_json()
    created_ids.append(created["id"])
    _, body = _get_list(client)
    item = next(item for item in body if item["id"] == created["id"])
    assert set(item) == {"id", "title", "author"}
    assert isinstance(item["id"], int)
    assert not isinstance(item["id"], bool)


# --- route: contents and order ------------------------------------------------


def test_added_book_appears_with_its_title_and_author(created_ids):
    client = web_client()
    created = _post(client, "List Fields Title", "List Fields Author").get_json()
    created_ids.append(created["id"])
    _, body = _get_list(client)
    listed = [item for item in body if item["id"] == created["id"]]
    assert len(listed) == 1
    assert listed[0]["title"] == "List Fields Title"
    assert listed[0]["author"] == "List Fields Author"


def test_books_listed_in_the_order_they_were_added(created_ids):
    client = web_client()
    first = _post(client, "Ordered First", "Ordered Author One").get_json()
    second = _post(client, "Ordered Second", "Ordered Author Two").get_json()
    third = _post(client, "Ordered Third", "Ordered Author Three").get_json()
    created_ids.extend([first["id"], second["id"], third["id"]])
    _, body = _get_list(client)
    ids = [item["id"] for item in body]
    assert ids.index(first["id"]) < ids.index(second["id"]) < ids.index(third["id"])


def test_full_list_is_in_ascending_id_order(created_ids):
    client = web_client()
    for index in range(3):
        created_ids.append(_post(client, f"Asc Title {index}", f"Asc Author {index}").get_json()["id"])
    _, body = _get_list(client)
    ids = [item["id"] for item in body]
    assert ids == sorted(ids)


def test_listing_twice_returns_the_same_order(created_ids):
    client = web_client()
    created_ids.append(_post(client, "Repeat One", "Repeat Author").get_json()["id"])
    created_ids.append(_post(client, "Repeat Two", "Repeat Author").get_json()["id"])
    _, first_read = _get_list(client)
    _, second_read = _get_list(client)
    assert first_read == second_read


def test_rejected_submission_does_not_appear_in_list(created_ids):
    client = web_client()
    rejected = _post(client, "", "Rejected Author")
    assert rejected.status_code == 400
    _, body = _get_list(client)
    assert all(item["title"] != "" for item in body)
    assert all(item["author"] != "Rejected Author" for item in body)


# --- service: list_books ------------------------------------------------------


def test_list_books_service_returns_rows_in_insertion_order():
    with db_session() as db:
        first = db.books.create(title="Service List First", author="Service Author")
        second = db.books.create(title="Service List Second", author="Service Author")
        ids = [row.id for row in list_books(db)]
        assert ids.index(first.id) < ids.index(second.id)


def test_list_books_service_excludes_a_removed_book():
    with db_session() as db:
        row = db.books.create(title="Removed Title", author="Removed Author")
        db.books.delete(id=row.id)
        assert row.id not in [r.id for r in list_books(db)]
