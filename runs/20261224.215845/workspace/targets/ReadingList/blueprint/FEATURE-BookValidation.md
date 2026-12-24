---
drydock_blueprint_id: 3d30d319-fc60-44fe-be31-9ef9dd1083f4
drydock_core_id: 3d30d319-fc60-44fe-be31-9ef9dd1083f4
---
# FEATURE: Book Validation

| Field       | Value |
|-------------|-------|
| Version     | 20261224 V1 |
| Description | A submission with an empty or whitespace-only title or author is rejected with a reason and is not stored. |
| Provides    | validation of POST /books |

## Purpose

Reject an empty title or author on `POST /books` with a clear error, so the reader learns why the book was not added. The rejected submission is never stored.

## Status

Specified.

## Trigger

The reader submits `POST /books` with a title or author that is empty after trimming surrounding whitespace, or missing.

## Route

Validation applies to `POST /books` (see FEATURE-BookEntry.md).

- Rejected submission: status `400`, JSON body `{"error": <non-empty string>}`. The error text is prose; the contract is the status and the `error` field.
- Valid submission: unchanged; it proceeds to storage and returns `201`.

## Behavior

1. Trim surrounding whitespace from `title` and `author`.
2. If either value is empty after trimming, or the key is absent, return `400` with an `error` field and do not call `db.books.create`.
3. Otherwise pass the submission to FEATURE-BookEntry.md unchanged.

## Database Interface

- None — persistence is owned by FEATURE-BookEntry.md.

## Programmatic Acceptance

=== AC book-validation-empty-title-rejected ===
Intent: A submission with an empty title is rejected with status 400, a non-empty error field, and no stored book.

from app_server.testing import web_client
from persistence.testing import db_session

title = ""
author = "Validation Probe Author"
client = web_client()
with db_session() as db:
    before = len(db.books.list())
response = client.post("/books", json={"title": title, "author": author})
assert response.status_code == 400
body = response.get_json()
assert "error" in body
assert isinstance(body["error"], str)
assert body["error"] != ""
with db_session() as db:
    after = len(db.books.list())
assert after == before
=== END AC book-validation-empty-title-rejected ===

=== AC book-validation-empty-author-rejected ===
Intent: A submission with an empty author is rejected with status 400, a non-empty error field, and no stored book.

from app_server.testing import web_client
from persistence.testing import db_session

title = "Validation Probe Title"
author = ""
client = web_client()
with db_session() as db:
    before = len(db.books.list())
response = client.post("/books", json={"title": title, "author": author})
assert response.status_code == 400
body = response.get_json()
assert "error" in body
assert isinstance(body["error"], str)
assert body["error"] != ""
with db_session() as db:
    after = len(db.books.list())
assert after == before
=== END AC book-validation-empty-author-rejected ===

=== AC book-validation-whitespace-author-rejected ===
Intent: A submission whose author is only whitespace is rejected with status 400 and is not stored.

from app_server.testing import web_client
from persistence.testing import db_session

title = "Whitespace Probe Title"
author = "   "
client = web_client()
with db_session() as db:
    before = len(db.books.list())
response = client.post("/books", json={"title": title, "author": author})
assert response.status_code == 400
body = response.get_json()
assert "error" in body
with db_session() as db:
    after = len(db.books.list())
assert after == before
=== END AC book-validation-whitespace-author-rejected ===

=== AC book-validation-valid-still-accepted ===
Intent: A submission with a non-empty title and author is still accepted with status 201, so validation never rejects a valid submission.

from app_server.testing import web_client

title = "Valid Probe Title"
author = "Valid Probe Author"
client = web_client()
response = client.post("/books", json={"title": title, "author": author})
assert response.status_code == 201
=== END AC book-validation-valid-still-accepted ===

## User Acceptance

- None.

## Guardrails

- Never reject a valid submission.
- Never accept an empty title or an empty author.
- A rejected submission is never stored.
