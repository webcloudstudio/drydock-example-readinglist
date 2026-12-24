# Evidence: Block 3 · Feature (block-3)

- block type: block
- date: 2026-12-24
- resulting state: closed/verified
- story points (combined assembled cost): 7993
- execution id: 20261224.220245.792Z-ac311adb

## Stories built
- Let a reader add a book with a title and author and see it in the list. (book-entry) [story]

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 800)
- implements: FEATURE-BookEntry.md (SP 1074)
- context: ARCHITECTURE.md (SP 1851)
- context: DATABASE.md (SP 1965)
- stack: flask_compact.md (SP 773)

## Build directory changes
- .drydock-tests/.gitignore
- app_server/__init__.py
- app_server/config.py
- app_server/routes.py
- app_server/services.py
- tests/test_book_entry.py
- tests/test_foundation.py

## Pre-build acceptance observation
- RED: 52a5f4a2-6394-5e10-815b-1bd55f3c28a2 (FEATURE-BookEntry.md)
  intent: Submitting a title and author to POST /books responds 201 with the stored book carrying the submitted title and author and an integer id.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "52a5f4a2-6394-5e10-815b-1bd55f3c28a2.py", line 7, in <module>
        assert response.status_code == 201
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 5d1d5587-65c3-5731-83f1-d7deb6e77e28 (FEATURE-BookEntry.md)
  intent: A book accepted by POST /books is read back from the store with the submitted title and author under the id the response returned.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "5d1d5587-65c3-5731-83f1-d7deb6e77e28.py", line 8, in <module>
        assert response.status_code == 201
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 52a5f4a2-6394-5e10-815b-1bd55f3c28a2 (FEATURE-BookEntry.md)
  intent: Submitting a title and author to POST /books responds 201 with the stored book carrying the submitted title and author and an integer id.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5d1d5587-65c3-5731-83f1-d7deb6e77e28 (FEATURE-BookEntry.md)
  intent: A book accepted by POST /books is read back from the store with the submitted title and author under the id the response returned.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
Build state is clear: `POST /books` is the only route in scope, the store is `persistence.open_database`, and `app_server/config.py` is named in ARCHITECTURE.md but does not exist yet. I'll add it along with the route, service, and blueprint wiring.Now the book-entry test suite. It reads every result back through the store or the parsed response, not through message text.Now the project suite, run through the declared runner, plus the staged dispatcher:Both suites pass (30 tests). Next I'll run the two declared book-entry acceptance assertions verbatim, outside the test files, so the spec's expectations are checked directly.RESULT: SUCCESS

`POST /books` now accepts `{"title", "author"}`, stores the book through `db.books.create`, and returns it as `201` with `{"id", "title", "author"}`. Both declared acceptance assertions for book-entry pass when run verbatim, and `sh bin/test.sh` and `sh sources/full_test.sh` both exit 0 with 30 tests passing.

FILES CHANGED:
- app_server/__init__.py
- app_server/config.py
- app_server/routes.py
- app_server/services.py
- tests/test_foundation.py
- tests/test_book_entry.py

SUMMARY:
- **`app_server/config.py`** (new): resolves the store DSN from `DATABASE_URL`, then `DATABASE_PATH`, then `data/app.db`, as ARCHITECTURE.md specifies. The file was named there but did not exist.
- **`app_server/services.py`** (new): `create_book(db, *, title, author)` calls `db.books.create` and returns the stored row. It has no Flask dependency.
- **`app_server/routes.py`** (new): a `books` Blueprint with `POST /books`. The handler only parses the JSON body and shapes the response.
- **`app_server/__init__.py`**: `create_app()` opens the store once with `open_database(database_dsn())`, stores the handle in `app.extensions["books_db"]`, and registers the Blueprint. The startup environment check still runs first.
- **`tests/test_foundation.py`**: the old `test_create_app_registers_no_routes_yet` asserted the pre-feature state, so it now asserts that `/books` and the static route are the only rules.
- **`tests/test_book_entry.py`** (new, 16 tests): status, body shape, field values, unicode and internal spacing, distinct ids, store read-back through `committed_session`, insertion order, the service, and config DSN precedence. Created rows are deleted by id in a fixture afterwards.

Verification I ran:
- `sh bin/test.sh`: 30 passed, exit 0.
- `sh sources/full_test.sh`: 30 passed, exit 0.
- The two declared AC scripts (`book-entry-post-returns-201`, `book-entry-stored-round-trip`) run standalone: both exit 0. Their POSTs left two rows in the provisioned test store, as the criteria themselves do.

Choices and gaps:
- **No validation here.** Empty or missing title/author are not rejected, because FEATURE-BookEntry.md assigns that to FEATURE-BookValidation (`book-reject-empty`). A missing field reaches the NOT NULL column and raises a `PersistenceError`. That is a sanitized 500 outside test mode, but the COMPASS guardrail against accepting empty values is not met until the validation block lands.
- The `staged sources/` directory was not modified.
- No Git commands were run.

<blueprint-decisions>
[{"spec":"FEATURE-BookEntry.md","severity":"Low","subject":"Malformed or incomplete submissions","decision":"Non-object JSON bodies are treated as empty and missing title/author are passed through as None. I did not add 400 responses because FEATURE-BookValidation owns rejection. The NOT NULL constraint then makes the store raise, which surfaces as a 500 outside TESTING. Is that acceptable until the validation block lands, or should a minimal 400 be added now?"}]
</blueprint-decisions>

FILES CHANGED:
- app_server/__init__.py
- app_server/config.py
- app_server/routes.py
- app_server/services.py
- tests/test_foundation.py
- tests/test_book_entry.py
