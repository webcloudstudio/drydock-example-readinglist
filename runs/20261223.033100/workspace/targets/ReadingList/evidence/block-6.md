# Evidence: Block 6 · Service (block-6)

- block type: block
- date: 2026-12-22
- resulting state: closed/verified
- story points (combined assembled cost): 4742
- execution id: 20261223.033726.341Z-0f47918b

## Stories built
- Remove a book from the reading list. (remove-book) [story]

## Acceptance tooling authorization
- FEATURE-RemoveBook.md#9daae189-c45b-5fee-a926-92b2e8f3879f: python-package=werkzeug; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 816)
- implements: FEATURE-RemoveBook.md (SP 951)
- context: ARCHITECTURE_compact.md (SP 388)
- context: DATABASE_compact.md (SP 251)
- stack: flask_compact.md (SP 773)

## Build directory changes
- app_server/books.py
- data/app.db-shm
- data/app.db-wal
- tests/test_foundation.py
- tests/test_remove_book.py

## Pre-build acceptance observation
- RED: 9daae189-c45b-5fee-a926-92b2e8f3879f (FEATURE-RemoveBook.md)
  intent: Deleting a book returns 204 with no body, and the book no longer appears in the list on the next read.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "9daae189-c45b-5fee-a926-92b2e8f3879f.py", line 10, in <module>
        assert removed.status_code == 204
               ^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 946803b6-39d5-5cbe-9c37-32233c1486b9 (FEATURE-RemoveBook.md)
  intent: Deleting a book that has already been removed returns 404 with a JSON error message.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "946803b6-39d5-5cbe-9c37-32233c1486b9.py", line 10, in <module>
        assert first.status_code == 204
               ^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 9daae189-c45b-5fee-a926-92b2e8f3879f (FEATURE-RemoveBook.md)
  intent: Deleting a book returns 204 with no body, and the book no longer appears in the list on the next read.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 946803b6-39d5-5cbe-9c37-32233c1486b9 (FEATURE-RemoveBook.md)
  intent: Deleting a book that has already been removed returns 404 with a JSON error message.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
Baseline is green (73 passed). Adding the delete route to `books.py`.Tightening the id parsing so signs and whitespace aren't silently accepted, and shortening the docstring.Updating the module docstring to cover removal, then writing the test file in the same style as the existing feature tests.One pre-existing foundation test pins the exact route set to add and list, so it fails once the declared delete route exists. Let me look at it before changing anything.This test's intent is "no undeclared routes." `books.remove_book` is declared by FEATURE-RemoveBook, so I'll add it to the allowed set and keep the guard intact.Block 6 (remove-book) is implemented, and the full suite passes: `sh bin/test.sh` ran 92 tests, all passing, exit 0.

**What changed**

- `app_server/books.py`: new `DELETE /books/<book_id>` route. It calls `db.books.delete(id=...)`, returns 204 with an empty body when a row comes back, and returns 404 with `{"error": ...}` when it gets `None`. The module docstring now mentions removal.
- `tests/test_remove_book.py` (new): 24 tests. They act through the HTTP client and read back through `db.books.list()`. They cover both declared acceptance behaviors, the only-the-requested-book guardrail, order preservation, boundaries, and idempotence.
- `tests/test_foundation.py`: one existing assertion changed. `test_create_app_registers_only_the_book_routes` pins the exact endpoint set to add and list, so it failed once the declared delete route existed. I added `books.remove_book` to the allowed set. The test still guards against undeclared routes. This is the only edit to an existing test, so please review it.

**Choices I made**

- Malformed ids (`abc`, `-1`, `1.5`, `1e3`) return the same JSON 404 as an unknown id, rather than Flask's HTML 404 or a 400. The spec only defines 204 and 404, so I chose 404 to keep the JSON error contract. Id parsing uses `isdecimal()`, so signs and whitespace are rejected.

**Not run**

- I did not run the two spec acceptance snippets verbatim. Their assertions are mirrored in `tests/test_remove_book.py`, and Drydock will execute the declared checks itself.
- `sources/full_test.sh` also exited 0. That is the same runner underneath, so it adds no separate evidence.

`git status` shows only the three files above. I did not stage or commit anything.

RESULT: SUCCESS

FILES CHANGED:
- app_server/books.py
- tests/test_remove_book.py
- tests/test_foundation.py

SUMMARY:
Added `DELETE /books/<book_id>` in the books blueprint, backed by `db.books.delete`: 204 with empty body when removed, 404 JSON `{"error": ...}` when no row matches or the id is malformed. Added `tests/test_remove_book.py` (24 tests). Updated the foundation route-set guard to allow the new declared endpoint. `sh bin/test.sh` → 92 passed, exit 0; `sh sources/full_test.sh` → exit 0.

<blueprint-decisions>
[{"spec":"FEATURE-RemoveBook.md","severity":"Low","subject":"Malformed id handling on DELETE /books/<id>","decision":"The spec defines only 204 and 404. Non-decimal path segments (e.g. 'abc', '-1', '1.5') return the same JSON 404 as an unknown id, instead of Flask's HTML 404 or a 400. This keeps the JSON error contract. Acceptable, or should malformed ids return 400 on replan?"}]
</blueprint-decisions>
