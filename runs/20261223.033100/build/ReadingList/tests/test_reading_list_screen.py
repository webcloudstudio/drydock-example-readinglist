"""Reading List page tests: GET / serves the page that adds, lists, and removes books.

Every test acts through the HTTP client, parses the returned HTML into structured values
(book rows, form controls, error region), and compares them with rows read back through the
persistence interface. Rows created by a test are deleted in teardown through ``db.books.delete``.
"""

from html.parser import HTMLParser
from types import SimpleNamespace

import pytest

import app_server.screen as screen_module
from app_server.books import database_dsn
from persistence import open_database


class _PageParser(HTMLParser):
    """Collects the structured pieces of the Reading List page that the tests compare."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.rows: list[dict] = []
        self.input_names: list[str] = []
        self.submit_buttons = 0
        self.error_regions: list[dict] = []
        self.empty_note_hidden: bool | None = None
        self._row: dict | None = None
        self._capture: str | None = None

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        classes = (attributes.get("class") or "").split()
        if tag == "li" and "book" in classes:
            self._row = {"id": int(attributes["data-id"]), "title": "", "author": "", "remove": None}
        elif tag == "span" and self._row is not None:
            if "title" in classes:
                self._capture = "title"
            elif "author" in classes:
                self._capture = "author"
        elif tag == "button" and self._row is not None and "remove" in classes:
            self._row["remove"] = int(attributes["data-id"])
        elif tag == "input":
            self.input_names.append(attributes.get("name", ""))
        elif tag == "button" and attributes.get("type") == "submit":
            self.submit_buttons += 1
        elif tag == "p" and attributes.get("id") == "form-error":
            self.error_regions.append({"role": attributes.get("role"), "hidden": "hidden" in attributes})
        elif tag == "p" and attributes.get("id") == "empty-note":
            self.empty_note_hidden = "hidden" in attributes

    def handle_endtag(self, tag):
        if tag == "span":
            self._capture = None
        elif tag == "li" and self._row is not None:
            self.rows.append(self._row)
            self._row = None

    def handle_data(self, data):
        if self._row is not None and self._capture is not None:
            key = self._capture
            self._row[key] = self._row[key] + data


def _page(client):
    response = client.get("/")
    assert response.status_code == 200
    parser = _PageParser()
    parser.feed(response.get_data(as_text=True))
    parser.close()
    return parser


def _row_ids(page):
    return [row["id"] for row in page.rows]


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


# --- Page response ---------------------------------------------------------------------


def test_root_returns_200_html(web_client):
    response = web_client.get("/")
    assert response.status_code == 200
    assert response.content_type.startswith("text/html")


def test_root_page_has_title_and_author_inputs(web_client):
    page = _page(web_client)
    assert sorted(page.input_names) == ["author", "title"]


def test_root_page_has_a_submit_control(web_client):
    assert _page(web_client).submit_buttons == 1


def test_root_page_has_an_error_region_hidden_until_needed(web_client):
    page = _page(web_client)
    assert page.error_regions == [{"role": "alert", "hidden": True}]


def test_root_page_is_idempotent(web_client):
    first = web_client.get("/").get_data(as_text=True)
    second = web_client.get("/").get_data(as_text=True)
    assert first == second


# --- Listing ---------------------------------------------------------------------------


def test_added_book_appears_on_page_with_title_and_author(web_client, store):
    _, created = store
    added = _add(web_client, created, "Screen Visible Title", "Screen Visible Author")
    rows = [row for row in _page(web_client).rows if row["id"] == added["id"]]
    assert rows == [
        {"id": added["id"], "title": "Screen Visible Title", "author": "by Screen Visible Author", "remove": added["id"]}
    ]


def test_page_lists_books_in_the_order_they_were_added(web_client, store):
    db, created = store
    first = _add(web_client, created, "Screen First Title", "Order Author")
    second = _add(web_client, created, "Screen Second Title", "Order Author")
    ids = _row_ids(_page(web_client))
    assert ids.index(first["id"]) < ids.index(second["id"])


def test_page_row_order_matches_store_order(web_client, store):
    db, _ = store
    stored_ids = [row.id for row in db.books.list()]
    assert _row_ids(_page(web_client)) == stored_ids


def test_page_shows_every_stored_book(web_client, store):
    db, created = store
    _add(web_client, created, "Dune", "Frank Herbert")
    _add(web_client, created, "Emma", "Jane Austen")
    listed = {row["id"]: (row["title"], row["author"]) for row in _page(web_client).rows}
    for row in db.books.list():
        assert listed[row.id] == (row.title, f"by {row.author}")


def test_page_row_count_matches_store_count(web_client, store):
    db, _ = store
    assert len(_page(web_client).rows) == len(db.books.list())


def test_each_row_has_a_remove_control_for_its_own_book(web_client, store):
    _, created = store
    _add(web_client, created, "Dune", "Frank Herbert")
    _add(web_client, created, "Emma", "Jane Austen")
    for row in _page(web_client).rows:
        assert row["remove"] == row["id"]


def test_title_is_shown_as_text_not_markup(web_client, store):
    _, created = store
    added = _add(web_client, created, "<b>Bold</b> & Co", "Escape Author")
    rows = [row for row in _page(web_client).rows if row["id"] == added["id"]]
    assert rows[0]["title"] == "<b>Bold</b> & Co"


def test_empty_reading_list_shows_no_rows_and_the_empty_note(web_client, monkeypatch):
    class EmptyDatabase:
        books = SimpleNamespace(list=lambda: [])

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

    monkeypatch.setattr(screen_module, "open_database", lambda dsn: EmptyDatabase())
    page = _page(web_client)
    assert page.rows == []
    assert page.empty_note_hidden is False


def test_non_empty_reading_list_hides_the_empty_note(web_client, store):
    _, created = store
    _add(web_client, created, "Dune", "Frank Herbert")
    assert _page(web_client).empty_note_hidden is True


# --- Adding ----------------------------------------------------------------------------


def test_rejected_empty_title_leaves_page_rows_unchanged(web_client, store):
    _, created = store
    before = _row_ids(_page(web_client))
    rejected = web_client.post("/books", json={"title": "", "author": "Reject Author"})
    assert rejected.status_code == 400
    assert "error" in rejected.get_json()
    assert _row_ids(_page(web_client)) == before


def test_rejected_empty_author_leaves_page_rows_unchanged(web_client, store):
    before = _row_ids(_page(web_client))
    rejected = web_client.post("/books", json={"title": "Dune", "author": ""})
    assert rejected.status_code == 400
    assert _row_ids(_page(web_client)) == before


# --- Removing --------------------------------------------------------------------------


def test_removed_book_no_longer_appears_on_page(web_client, store):
    _, created = store
    added = _add(web_client, created, "Dune", "Frank Herbert")
    assert web_client.delete(f"/books/{added['id']}").status_code == 204
    assert added["id"] not in _row_ids(_page(web_client))


def test_removing_one_book_keeps_the_others_in_order(web_client, store):
    _, created = store
    first = _add(web_client, created, "First", "A")
    second = _add(web_client, created, "Second", "B")
    third = _add(web_client, created, "Third", "C")
    assert web_client.delete(f"/books/{second['id']}").status_code == 204
    ids = _row_ids(_page(web_client))
    assert second["id"] not in ids
    assert ids.index(first["id"]) < ids.index(third["id"])


def test_removing_the_only_added_book_drops_it_from_page_and_store(web_client, store):
    db, created = store
    before = set(_row_ids(_page(web_client)))
    solo = _add(web_client, created, "Solo", "Only Author")
    assert web_client.delete(f"/books/{solo['id']}").status_code == 204
    assert solo["id"] not in _row_ids(_page(web_client))
    assert set(_row_ids(_page(web_client))) == before
    assert solo["id"] not in [row.id for row in db.books.list()]
