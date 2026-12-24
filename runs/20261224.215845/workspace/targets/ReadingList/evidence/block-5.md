# Evidence: Block 5 · Service (block-5)

- block type: block
- date: 2026-12-24
- resulting state: closed/verified
- story points (combined assembled cost): 8163
- execution id: 20261224.220509.017Z-4920662a

## Stories built
- Let a reader remove a book so it is omitted from the next read. (book-remove) [story]

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 800)
- implements: FEATURE-BookRemove.md (SP 1254)
- context: ARCHITECTURE.md (SP 1851)
- context: DATABASE.md (SP 1965)
- stack: flask_compact.md (SP 773)

## Build directory changes
- app_server/routes.py
- app_server/services.py
- data/app.db-shm
- data/app.db-wal
- tests/test_book_remove.py
- tests/test_foundation.py

## Pre-build acceptance observation
- RED: bd5bdee2-8061-5bad-a520-78fe95b050bc (FEATURE-BookRemove.md)
  intent: Deleting an existing book responds 204 with an empty body.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "bd5bdee2-8061-5bad-a520-78fe95b050bc.py", line 10, in <module>
        assert response.status_code == 204
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: f1d6b581-8cc9-50d3-bd17-e4e8afa13678 (FEATURE-BookRemove.md)
  intent: After a book is deleted, the next GET /books no longer contains its id.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "f1d6b581-8cc9-50d3-bd17-e4e8afa13678.py", line 10, in <module>
        assert deleted.status_code == 204
               ^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 440b4b97-927d-5fab-8556-c16dad17d201 (FEATURE-BookRemove.md)
  intent: Deleting a book that was already removed responds 404 with an error field, so a missing id is never reported as success.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "440b4b97-927d-5fab-8556-c16dad17d201.py", line 10, in <module>
        assert first.status_code == 204
               ^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: bd5bdee2-8061-5bad-a520-78fe95b050bc (FEATURE-BookRemove.md)
  intent: Deleting an existing book responds 204 with an empty body.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: f1d6b581-8cc9-50d3-bd17-e4e8afa13678 (FEATURE-BookRemove.md)
  intent: After a book is deleted, the next GET /books no longer contains its id.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 440b4b97-927d-5fab-8556-c16dad17d201 (FEATURE-BookRemove.md)
  intent: Deleting a book that was already removed responds 404 with an error field, so a missing id is never reported as success.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
Baseline is green (60 passed). Now I'll add the service function, the route, and the tests.Now the test file, following the style of the existing book tests.Running the full suite, then the three declared acceptance assertions directly against the app.Two failures. The first is my own mistake: `db.books.delete` returns `BooksDeleteOutput`, not `BookRow`. The second is an existing foundation test that pins the route set to `/books` only, which this step legitimately extends. Checking the schema export before fixing both.The suite is green at 77 passed. I'll confirm the staged gate script also exits zero, since that is the release verdict.RESULT: SUCCESS

FILES CHANGED:
- app_server/routes.py
- app_server/services.py
- tests/test_book_remove.py
- tests/test_foundation.py

SUMMARY:
- **Service** (`app_server/services.py`): added `delete_book(db, *, id)`, which calls `db.books.delete(id=id)` and returns its result. It returns `None` when no book matches, so a missing id is never reported as success.
- **Route** (`app_server/routes.py`): added `DELETE /books/<book_id>`.
  - A row returned gives `204` with an empty body.
  - No row, a repeat delete, or a non-digit / zero / negative id gives `404` with JSON `{"error": "no book with that id"}`.
  - The path segment is taken as text and checked with a digits-only regex, so bad ids get the same JSON 404 instead of Flask's HTML 404.
- **Tests** (`tests/test_book_remove.py`, new): 22 tests covering the 204 status and empty body, absence from the next list read and from the store, order preservation after a removal, repeat deletes returning 404 with a non-empty error string, unknown and malformed ids, and the service's return values. They use the shared `committed_session` cleanup fixture, as the existing book tests do.
- **Existing test changed** (`tests/test_foundation.py`): `test_create_app_registers_only_the_book_entry_route` asserted the route set was just `/books`. That is no longer true once `/books/<book_id>` exists, so I renamed it to `test_create_app_registers_only_the_book_routes` and updated the expected paths. This is a stale expectation, not a declared acceptance assertion, but I want you to see the change.

Checks run:
- `sh bin/test.sh`: 77 passed, exit 0 (baseline was 60 passed before this step).
- `sh sources/full_test.sh`: 77 passed, exit 0. The staged file is unchanged.
- The three declared acceptance assertions (`book-remove-delete-returns-204`, `book-remove-absent-from-next-read`, `book-remove-repeat-delete-404`) were run as a standalone script against `web_client()`, and all passed. Drydock runs the criteria itself, so that verdict is its own.
- `sh -n bin/test.sh`: POSIX syntax OK.

Blockers: none. No Git history was touched, and nothing under `sources/`, `persistence/`, or the protected Drydock artifacts was modified.
