# Evidence: Block 4 · Service (block-4)

- block type: block
- date: 2026-12-22
- resulting state: closed/verified
- story points (combined assembled cost): 5705
- execution id: 20261223.033545.988Z-f7dc4fdd

## Stories built
- Add a book with a title and author to the reading list. (add-book) [story]

## Acceptance tooling authorization
- FEATURE-AddBook.md#ba59e56d-69e6-514c-af6c-0021483bbdd1: python-package=werkzeug; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 816)
- implements: FEATURE-AddBook.md (SP 1892)
- context: ARCHITECTURE_compact.md (SP 388)
- context: DATABASE_compact.md (SP 251)
- stack: flask_compact.md (SP 773)

## Build directory changes
- app_server/__init__.py
- app_server/books.py
- data/app.db-shm
- data/app.db-wal
- tests/test_add_book.py
- tests/test_foundation.py

## Pre-build acceptance observation
- RED: ba59e56d-69e6-514c-af6c-0021483bbdd1 (FEATURE-AddBook.md)
  intent: Posting a title and author returns 201 with the book, and the stored book has that title and author.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "ba59e56d-69e6-514c-af6c-0021483bbdd1.py", line 8, in <module>
        assert response.status_code == 201
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: c6aa9e18-eb38-50c6-b008-63ca3407882c (FEATURE-AddBook.md)
  intent: A title and author padded with surrounding spaces are stored and returned without the padding.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "c6aa9e18-eb38-50c6-b008-63ca3407882c.py", line 10, in <module>
        assert response.status_code == 201
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 8cad6219-38e0-5d7f-b997-6c45e797978d (FEATURE-AddBook.md)
  intent: A submission with an empty title returns 400 with a JSON error naming the title, and stores no book.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "8cad6219-38e0-5d7f-b997-6c45e797978d.py", line 9, in <module>
        assert response.status_code == 400
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 5ca16514-9535-582c-b9ae-7f7437e6ee1e (FEATURE-AddBook.md)
  intent: A submission with an empty author returns 400 with a JSON error naming the author, and stores no book.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "5ca16514-9535-582c-b9ae-7f7437e6ee1e.py", line 9, in <module>
        assert response.status_code == 400
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 470910d5-4e56-5395-873f-8be2b19c8b46 (FEATURE-AddBook.md)
  intent: A title made only of spaces returns 400 with a JSON error naming the title, and stores no book.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "470910d5-4e56-5395-873f-8be2b19c8b46.py", line 10, in <module>
        assert response.status_code == 400
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: ba59e56d-69e6-514c-af6c-0021483bbdd1 (FEATURE-AddBook.md)
  intent: Posting a title and author returns 201 with the book, and the stored book has that title and author.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c6aa9e18-eb38-50c6-b008-63ca3407882c (FEATURE-AddBook.md)
  intent: A title and author padded with surrounding spaces are stored and returned without the padding.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 8cad6219-38e0-5d7f-b997-6c45e797978d (FEATURE-AddBook.md)
  intent: A submission with an empty title returns 400 with a JSON error naming the title, and stores no book.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5ca16514-9535-582c-b9ae-7f7437e6ee1e (FEATURE-AddBook.md)
  intent: A submission with an empty author returns 400 with a JSON error naming the author, and stores no book.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 470910d5-4e56-5395-873f-8be2b19c8b46 (FEATURE-AddBook.md)
  intent: A title made only of spaces returns 400 with a JSON error naming the title, and stores no book.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
Now I'll write the blueprint, wire it into the factory, and update the foundation test that asserted "no routes".The add-book story is implemented and the full suite passes: 59 tests, including the 37 existing ones, exit 0 from both `sh bin/test.sh` and `sh sources/full_test.sh`.

**What changed**

- `app_server/books.py` (new): the `books_bp` blueprint with `POST /books`. It validates with `validate_book`, stores through `db.books.create`, and returns 201 with `{id, title, author}`. A validation failure returns 400 with `{"error": "title must not be empty"}` or the author equivalent. Each request opens its own store handle and closes it, so no connection is shared across threads.
- `app_server/__init__.py`: `create_app()` registers the blueprint. Nothing runs at import time.
- `tests/test_add_book.py` (new): 28 tests covering the three declared acceptance behaviors (store and return, trimming, rejection with no stored row), malformed input, ordering, distinct ids, and DSN resolution. They act through the HTTP client and read back through `db.books.list()`. Each test deletes the rows it created.
- `tests/test_foundation.py`: one test changed. `test_create_app_registers_no_routes` asserted the factory had no routes, which this story makes false. It now allows only `static` and `books.add_book`. This is a foundation test, not a declared acceptance assertion, but it is a change to an existing test, so please review it.

**Choices I made**

- A missing or non-text `title` or `author` (including a non-JSON body) is treated as empty and rejected with 400 naming that field. The spec does not cover this case.
- The store DSN is resolved in `books.py` as `DATABASE_URL`, then `DATABASE_PATH`, then `data/app.db`, matching the architecture note. It is not yet a shared settings module; later blocks may want to move it there.

**Not run**

- I did not run the three AC scripts directly. The test suite covers the same behaviors, and the Drydock harness owns the acceptance verdict.

RESULT: SUCCESS

FILES CHANGED:
- app_server/__init__.py
- app_server/books.py
- tests/test_foundation.py
- tests/test_add_book.py

SUMMARY:
Added `POST /books` in a `books_bp` blueprint, registered in `create_app()`. It validates title and author with `validate_book`, stores via `db.books.create`, and returns 201 with the stored book or 400 with a JSON error naming the empty field. Added 28 tests in `tests/test_add_book.py` that read state back through the persistence interface and clean up their rows. Updated one foundation test that asserted no routes existed. Full suite: 59 passed, exit 0.

<blueprint-decisions>
[{"spec":"FEATURE-AddBook.md","severity":"Low","subject":"Non-text or missing title/author values","decision":"The spec only covers empty strings. I treat a missing or non-string title or author as empty and return 400 naming that field, so the store is never reached. Is that acceptable?"}]
</blueprint-decisions>
