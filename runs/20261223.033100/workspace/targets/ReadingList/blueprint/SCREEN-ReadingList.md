---
drydock_blueprint_id: 78e9588f-8286-4ae8-b1e5-854cc2d6df8e
drydock_core_id: 78e9588f-8286-4ae8-b1e5-854cc2d6df8e
---
# SCREEN: Reading List

| Field       | Value |
|-------------|-------|
| Version     | 20261222 V1 |
| Description | The browser page for adding, viewing in insertion order, and removing books. |
| Depends On  | FEATURE-AddBook.md, FEATURE-ListBooks.md, FEATURE-RemoveBook.md |
| Provides    | GET / |
| Route       | / |
| Parent      | — |
| Main Menu   | — |
| Sub Menu    | — |
| Tab Order   | — |

## Purpose

The reader uses one page to add a book by title and author, to see the reading list in the order the books were added, and to remove a book from the list.

## Layout

- A form with a `title` input and an `author` input, and a submit control.
- The ordered list of books, oldest first, one row per book.
- A remove control on each book row.
- Plain CSS embedded in the page.

## Interactions

- Submitting the form calls `POST /books`. On a 201 response the page shows the new book in the list. On a 400 response the page shows the error message returned by the route next to the form.
- Loading the page calls `GET /books` and renders the books in the order returned.
- Activating a remove control calls `DELETE /books/{id}` for that book and re-renders the list without it.

## Database Interface

- None — persistence is owned by FEATURE-AddBook.md, FEATURE-ListBooks.md, and FEATURE-RemoveBook.md.

## Programmatic Acceptance

=== AC screen-root-page ===
Intent: The root route serves an HTML page with status 200.

from app_server.testing import web_client

client = web_client()
page = client.get("/")
assert page.status_code == 200
assert "text/html" in page.content_type
=== END AC screen-root-page ===

=== AC screen-added-book-visible ===
Intent: A book the reader adds appears on the page after the page is loaded.

from app_server.testing import web_client

title = "Screen Visible Title"
author = "Screen Visible Author"
client = web_client()
added = client.post("/books", json={"title": title, "author": author})
assert added.status_code == 201
page = client.get("/")
assert page.status_code == 200
assert title in page.get_data(as_text=True)
=== END AC screen-added-book-visible ===

=== AC screen-order-on-page ===
Intent: Two books added in sequence appear on the page with the earlier book first.

from app_server.testing import web_client

first = "Screen First Title"
second = "Screen Second Title"
client = web_client()
r1 = client.post("/books", json={"title": first, "author": "Order Author"})
assert r1.status_code == 201
r2 = client.post("/books", json={"title": second, "author": "Order Author"})
assert r2.status_code == 201
body = client.get("/").get_data(as_text=True)
assert body.index(first) < body.index(second)
=== END AC screen-order-on-page ===

=== AC screen-rejection-reported ===
Intent: A submission with an empty title is rejected with status 400, which the page reports as an error.

from app_server.testing import web_client

client = web_client()
rejected = client.post("/books", json={"title": "", "author": "Reject Author"})
assert rejected.status_code == 400
body = rejected.get_json()
assert isinstance(body, dict)
assert "error" in body
=== END AC screen-rejection-reported ===

## User Acceptance

- None.

## Guardrails

- The page never presents books in an order other than the order they were added.
- The page never offers a submission whose title or author is empty as a successful add.
- The page presents the complete list the application returns and does not filter or hide books.
