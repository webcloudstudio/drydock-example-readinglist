"""Book entry: POST /books stores a book through db.books.create and returns it with 201."""

import pytest
from flask import Flask

from app_server import create_app
from app_server.config import database_dsn
from app_server.services import create_book
from app_server.testing import web_client
from persistence import Database
from persistence.schema import BookRow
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


def _stored_rows():
    with committed_session() as db:
        return db.books.list()


# --- route: status and body ---------------------------------------------------


def test_post_books_returns_201(created_ids):
    response = _post(web_client(), "Status Title", "Status Author")
    created_ids.append(response.get_json()["id"])
    assert response.status_code == 201


def test_post_books_body_carries_submitted_title_and_author(created_ids):
    response = _post(web_client(), "Entry Probe Title", "Entry Probe Author")
    body = response.get_json()
    created_ids.append(body["id"])
    assert body["title"] == "Entry Probe Title"
    assert body["author"] == "Entry Probe Author"


def test_post_books_body_id_is_an_integer(created_ids):
    body = _post(web_client(), "Id Title", "Id Author").get_json()
    created_ids.append(body["id"])
    assert isinstance(body["id"], int)
    assert not isinstance(body["id"], bool)


def test_post_books_body_has_exactly_id_title_and_author(created_ids):
    body = _post(web_client(), "Shape Title", "Shape Author").get_json()
    created_ids.append(body["id"])
    assert set(body) == {"id", "title", "author"}


def test_post_books_preserves_unicode_and_internal_spacing(created_ids):
    title = "Résumé  of   Ωmega"
    author = "Ålice Ünder  the Sea"
    body = _post(web_client(), title, author).get_json()
    created_ids.append(body["id"])
    assert body["title"] == title
    assert body["author"] == author


def test_two_posts_receive_distinct_ids(created_ids):
    client = web_client()
    first = _post(client, "Distinct One", "Author One").get_json()
    second = _post(client, "Distinct Two", "Author Two").get_json()
    created_ids.extend([first["id"], second["id"]])
    assert first["id"] != second["id"]


# --- route: store round trip --------------------------------------------------


def test_posted_book_is_read_back_from_store_with_submitted_values(created_ids):
    body = _post(web_client(), "Stored Probe Title", "Stored Probe Author").get_json()
    created_ids.append(body["id"])
    matches = [row for row in _stored_rows() if row.id == body["id"]]
    assert len(matches) == 1
    assert matches[0].title == "Stored Probe Title"
    assert matches[0].author == "Stored Probe Author"


def test_two_posts_appear_in_store_in_insertion_order(created_ids):
    client = web_client()
    first = _post(client, "Order Entry First", "Order Author One").get_json()
    second = _post(client, "Order Entry Second", "Order Author Two").get_json()
    created_ids.extend([first["id"], second["id"]])
    ids = [row.id for row in _stored_rows()]
    assert ids.index(first["id"]) < ids.index(second["id"])


# --- service ------------------------------------------------------------------


def test_create_book_service_returns_stored_row_with_submitted_values():
    with db_session() as db:
        row = create_book(db, title="Service Title", author="Service Author")
        assert isinstance(row, BookRow)
        assert isinstance(row.id, int)
        assert row.title == "Service Title"
        assert row.author == "Service Author"


def test_create_book_service_row_is_listed_by_store():
    with db_session() as db:
        row = create_book(db, title="Service Listed", author="Service Listed Author")
        ids = [r.id for r in db.books.list()]
        assert row.id in ids


# --- application wiring -------------------------------------------------------


def test_create_app_opens_store_once_and_exposes_handle():
    app = create_app()
    assert isinstance(app.extensions["books_db"], Database)


def test_create_app_registers_post_on_books_route():
    methods_by_path: dict[str, set[str]] = {}
    for rule in create_app().url_map.iter_rules():
        methods_by_path.setdefault(rule.rule, set()).update(rule.methods)
    assert "POST" in methods_by_path["/books"]


def test_database_dsn_prefers_database_url_over_path():
    assert database_dsn({"DATABASE_URL": "sqlite:///x.db", "DATABASE_PATH": "y.db"}) == "sqlite:///x.db"


def test_database_dsn_falls_back_to_database_path():
    assert database_dsn({"DATABASE_PATH": "y.db"}) == "y.db"


def test_database_dsn_defaults_to_data_app_db():
    assert database_dsn({}) == "data/app.db"


def test_application_is_flask_instance():
    assert isinstance(create_app(), Flask)
