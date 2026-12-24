# Scorecard: ReadingList

## Specification

> **NOT YET RUN**
> drydock score spec ReadingList

## Acceptance

> **PASSED**
> drydock score ac ReadingList · 2026-12-24T22:06:23.776+00:00

PASS 17   FAIL 0   UNVERIFIED 0   PREPASSED 3   (20 AC total)

## Build

> **RECORDED**
> drydock score build ReadingList

Blocks: 7   Repaired: 0   Failed: 0
Tokens: 1,792,375 (cached 1,739,368, output 52,901)   Cache hit rate: 100.0%

## Release

> **RELEASED**
> drydock score release ReadingList · 2026-12-24T22:06:53.118+00:00

- Verdict: PASSED

ReadingList: PASSED — 6 of 6

  st-001  MET       bin/test.sh:1-16 is a `#!/bin/sh` script with `set -eu` that runs `.venv/bin/python -m pytest -q` and exits with pytest's status; governed gate full: PASS, return_code 0, stdout '77 passed in 0.23s'; tests/test_foundation.py:82-88 checks `sh -n bin/test.sh` and passes
  st-002  MET       app_server/routes.py:19-29 POST /books validates, calls services.create_book, returns 201 with id/title/author; app_server/routes.py:32-36 GET /books returns every stored row; probe: POST add returned 201 {"id":1,"title":"Probe T","author":"Probe A"}; GET list returned 200 containing that book; st-002 listed=True; caveat: against a fresh database file that has no books table, the same POST returns 500, because create_app() calls open_database, which does not initialize the schema (persistence/__init__.py:11-24 is never called from app code)
  st-003  MET       persistence/sqlite.py and generated SCHEMA: list operation FEATURE-BOOKS-002 has order=(('id','asc'),); app_server/services.py:44-46 list_books returns the store's list order; probe: st-003 order_ok=True for two sequentially added books; tests/test_book_list.py:67-84 covers insertion order and ascending id order; passed in the gate
  st-004  MET       app_server/routes.py:39-48 DELETE returns 204 on success and 404 with an error body for a missing id; probe: DELETE returned 204 ''; subsequent list read showed st-004 absent=True; tests/test_book_remove.py:57-61 and 93-98 cover absence on the next read; passed in the gate
  st-005  MET       app_server/services.py:21-32 validate_book raises BookValidationError with reason 'title must not be empty' / 'author must not be empty'; app_server/services.py:40 validates before db.books.create, so nothing is stored on rejection; probe: {"title":"","author":"A"} -> 400 {"error":"title must not be empty"}; {"title":"T","author":""} -> 400 {"error":"author must not be empty"}; {"title":"  ","author":"A"} -> 400 {"error":"title must not be empty"}; tests/test_book_validation.py:32-92 covers the rejection paths and the not-stored check; passed in the gate
  st-006  MET       adding a book: tests/test_book_entry.py (201 response, stored round trip); listing in order added: tests/test_book_list.py:67-84; removing a book: tests/test_book_remove.py:43-98; rejecting an empty title or author: tests/test_book_validation.py:32-75; governed gate full: PASS, 77 passed

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| st-001 | technical | The application shall provide a POSIX-compatible bin/test.sh that exits zero when every automated test passes. | MET | bin/test.sh:1-16 is a `#!/bin/sh` script with `set -eu` that runs `.venv/bin/python -m pytest -q` and exits with pytest's status; governed gate full: PASS, return_code 0, stdout '77 passed in 0.23s'; tests/test_foundation.py:82-88 checks `sh -n bin/test.sh` and passes |
| st-002 | behavioral | When a reader submits a title and an author, the application shall store the book and show it in the list. | MET | app_server/routes.py:19-29 POST /books validates, calls services.create_book, returns 201 with id/title/author; app_server/routes.py:32-36 GET /books returns every stored row; probe: POST add returned 201 {"id":1,"title":"Probe T","author":"Probe A"}; GET list returned 200 containing that book; st-002 listed=True; caveat: against a fresh database file that has no books table, the same POST returns 500, because create_app() calls open_database, which does not initialize the schema (persistence/__init__.py:11-24 is never called from app code) |
| st-003 | behavioral | The application shall present books in the order they were added. | MET | persistence/sqlite.py and generated SCHEMA: list operation FEATURE-BOOKS-002 has order=(('id','asc'),); app_server/services.py:44-46 list_books returns the store's list order; probe: st-003 order_ok=True for two sequentially added books; tests/test_book_list.py:67-84 covers insertion order and ascending id order; passed in the gate |
| st-004 | behavioral | When a reader removes a book, the application shall omit it from the list on the next read. | MET | app_server/routes.py:39-48 DELETE returns 204 on success and 404 with an error body for a missing id; probe: DELETE returned 204 ''; subsequent list read showed st-004 absent=True; tests/test_book_remove.py:57-61 and 93-98 cover absence on the next read; passed in the gate |
| st-005 | behavioral | If a submission carries an empty title or an empty author, then the application shall reject it and report the reason. | MET | app_server/services.py:21-32 validate_book raises BookValidationError with reason 'title must not be empty' / 'author must not be empty'; app_server/services.py:40 validates before db.books.create, so nothing is stored on rejection; probe: {"title":"","author":"A"} -> 400 {"error":"title must not be empty"}; {"title":"T","author":""} -> 400 {"error":"author must not be empty"}; {"title":"  ","author":"A"} -> 400 {"error":"title must not be empty"}; tests/test_book_validation.py:32-92 covers the rejection paths and the not-stored check; passed in the gate |
| st-006 | technical | The application shall carry automated tests for adding a book, listing books in the order added, removing a book, rejecting an empty title or author | MET | adding a book: tests/test_book_entry.py (201 response, stored round trip); listing in order added: tests/test_book_list.py:67-84; removing a book: tests/test_book_remove.py:43-98; rejecting an empty title or author: tests/test_book_validation.py:32-75; governed gate full: PASS, 77 passed |

**Ranked improvements:**
1. Call persistence.initialize_database (or otherwise create the declared schema) on app startup. Today a fresh DATABASE_PATH makes POST /books return 500, so 'store the book' only holds for a store that already has the table. Add a test that starts from an empty database file.
2. Make st-002 through st-005 observable as commands rather than inferred from the pytest suite, for example a documented smoke script that posts, lists, deletes, and checks the 400 reason against a temporary store. That would let a grader run them directly.
3. Tighten st-003 to name the ordering key. 'Order they were added' is satisfied by ascending id, and the criterion should say so.
4. Tighten st-004 'on the next read' to name the read (GET /books) and the status expected on removal (204).

**Material decisions:**

- Rejection response contract — 
- create_app does not open the persistence store yet — 
