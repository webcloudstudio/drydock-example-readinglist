# Evidence: Block 5 · Service (block-5)

- block type: block
- date: 2026-12-22
- resulting state: closed/verified
- story points (combined assembled cost): 5482
- execution id: 20261223.043848.723Z-17ada653

## Stories built
- A reader removes a book so it no longer appears in the list. (book-remove) [story]

## Acceptance tooling authorization
- FEATURE-BookRemove.md#d6f6c230-58b4-5b1c-bf1b-5a8dc78caa07: python-package=flask; scope=test; authorization=existing Target environment
- FEATURE-BookRemove.md#c5efb295-a524-56f2-81f4-3b0d467b0f5b: python-package=flask; scope=test; authorization=existing Target environment
- FEATURE-BookRemove.md#fc7e7642-8cb1-5c98-9b85-404e1a6232a3: python-package=flask; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 871)
- implements: FEATURE-BookRemove.md (SP 1630)
- context: ARCHITECTURE_compact.md (SP 435)
- context: DATABASE_compact.md (SP 250)
- stack: flask_compact.md (SP 773)

## Build directory changes
- app_server/routes.py
- app_server/services.py
- tests/test_book_remove.py

## Pre-build acceptance observation
- RED: d6f6c230-58b4-5b1c-bf1b-5a8dc78caa07 (FEATURE-BookRemove.md)
  intent: Deleting a book by its id answers 204, and a later list no longer shows that book.
  return code: 1
  stdout:
    404
  stderr:
    Traceback (most recent call last):
      File "d6f6c230-58b4-5b1c-bf1b-5a8dc78caa07.py", line 11, in <module>
        assert response.status_code == 204
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: c5efb295-a524-56f2-81f4-3b0d467b0f5b (FEATURE-BookRemove.md)
  intent: Deleting the same book a second time answers 404 and leaves the list unchanged.
  return code: 1
  stdout:
    404
  stderr:
    Traceback (most recent call last):
      File "c5efb295-a524-56f2-81f4-3b0d467b0f5b.py", line 10, in <module>
        assert first.status_code == 204
               ^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: fc7e7642-8cb1-5c98-9b85-404e1a6232a3 (FEATURE-BookRemove.md)
  intent: Removing a middle book leaves the other books in the order they were added.
  return code: 1
  stdout:
    404
  stderr:
    Traceback (most recent call last):
      File "fc7e7642-8cb1-5c98-9b85-404e1a6232a3.py", line 14, in <module>
        assert response.status_code == 204
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: d6f6c230-58b4-5b1c-bf1b-5a8dc78caa07 (FEATURE-BookRemove.md)
  intent: Deleting a book by its id answers 204, and a later list no longer shows that book.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    204
    200
- PASS: c5efb295-a524-56f2-81f4-3b0d467b0f5b (FEATURE-BookRemove.md)
  intent: Deleting the same book a second time answers 404 and leaves the list unchanged.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    204
    404
- PASS: fc7e7642-8cb1-5c98-9b85-404e1a6232a3 (FEATURE-BookRemove.md)
  intent: Removing a middle book leaves the other books in the order they were added.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    204

## Build summary
I'll start by inspecting the build directory and the existing files.The combined output was too large, so I'll read the key files separately.The persistence layer is shipped and I shouldn't edit it. Next I'll check the generated schema for the delete operation, the testing helpers, and the staged `sources/full_test.sh`.The shipped `schema.py` already exposes `db.books.delete(id=...)`, which returns `BooksDeleteOutput` or `None` when nothing matched. Before changing anything I'll record a baseline by running the project's own test command.Baseline is 42 passing. Now I'll add the service function, keeping Flask out of it.The docstring summary line is long, so I'll shorten it before moving on.Next, the route. The handler only maps the service result to 204 or 404.Now the tests. Route-level tests need committed rows, because the route opens its own connection and can't see a rollback-session transaction. So I'll follow the committed-row-with-marker pattern from `test_book_add.py`.The repeat-delete test currently checks list state by substring counting. I'll change it to read the stored ids back, which is a stronger oracle.Now I'll run the full suite through the project's own entry point.All 58 pass, which is the baseline 42 plus 16 new tests. The declared acceptance criteria are the Definition of Done, and they use the rollback fixture. Run standalone, they would hit the no-harness path, where the route can't see uncommitted setup rows, so I'll look at the staged acceptance helper to see how Drydock runs them.The harness wraps each criterion in one shared acceptance transaction. I'll emulate that in a scratch script outside the application to check the three declared criteria, keeping the script out of the build directory.All three declared criteria pass under the emulated harness. One more spec statement to check: the Sequence says "Identifiers are not reused." The schema is `INTEGER PRIMARY KEY` without `AUTOINCREMENT`, which can reuse the id of a deleted last row. I'll verify that in a scratch database rather than the app store.Confirmed: deleting the highest id and inserting again reuses that id. That contradicts the spec's "Identifiers are not reused." The fix belongs in `DATABASE.md` and the generated `schema.sql`, which are protected or generated, so I won't edit them here. I'll check what changed in the working tree and clean up the scratch files.RESULT: SUCCESS

The DELETE /books/{id} route is in place: it returns 204 when a book is removed and 404 when no book has that id, and a later GET /books omits the removed book. The project suite passes (58 tests, up from 42). One guardrail from the spec is not met, described under BLOCKERS.

FILES CHANGED:
- app_server/services.py
- app_server/routes.py
- tests/test_book_remove.py

SUMMARY:
- `services.remove_book(db, book_id)` calls `db.books.delete(id=...)` and returns `True` when a row was removed, `False` otherwise. It has no Flask import.
- `routes.py` adds `DELETE /books/<int:book_id>`. It returns 204 with an empty body on removal and `"book not found", 404` otherwise. Non-integer ids fall through to Flask's 404.
- `tests/test_book_remove.py` adds 16 tests. Service tests run in a rollback session. Route tests use committed rows with a marker fixture, as in `test_book_add.py`, and read state back through the store and the list page. They cover: removal, a second delete returning 404, unknown ids, other books untouched, and order preserved after a middle removal.
- Checks run:
  - `sh bin/test.sh` (run from the application root): 58 passed, exit 0.
  - The three declared criteria (`remove-by-id`, `remove-repeat-is-not-found`, `remove-keeps-order`) run through a scratch runner that wraps each one in a shared acceptance transaction, as the harness does: all PASS. This is my emulation, not Drydock's own execution. The runner was in `/tmp` and I've removed it.
- Choices I made: a 404 body of plain text `book not found`. Route id type is `<int:...>`.

BLOCKERS:
- The spec says "Identifiers are not reused," but the generated `schema.sql` declares `"id" INTEGER PRIMARY KEY` without `AUTOINCREMENT`. I confirmed in a scratch SQLite database that deleting the highest id and inserting again reuses that id. I did not add a test for this because it would fail and leave the suite red. Fixing it means adding `AUTOINCREMENT` to the `books` id in `DATABASE.md` and regenerating `schema.sql`. Both are outside this build's write authority.

<blueprint-decisions>
[{"spec":"FEATURE-BookRemove.md","severity":"Material","subject":"Identifiers are not reused","decision":"The Sequence says identifiers are not reused, but the generated books table uses INTEGER PRIMARY KEY without AUTOINCREMENT, so deleting the highest id lets the next insert reuse it (verified in a scratch SQLite store). I did not edit schema.sql or DATABASE.md (generated/protected). The fix is AUTOINCREMENT in DATABASE.md, then regenerate. Should that change on replan?"}]
</blueprint-decisions>
