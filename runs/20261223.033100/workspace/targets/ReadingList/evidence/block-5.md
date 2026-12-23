# Evidence: Block 5 · Service (block-5)

- block type: block
- date: 2026-12-22
- resulting state: closed/verified
- story points (combined assembled cost): 4772
- execution id: 20261223.033640.674Z-4b4211dd

## Stories built
- List the books in the order they were added. (list-books) [story]

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 816)
- implements: FEATURE-ListBooks.md (SP 1006)
- context: ARCHITECTURE_compact.md (SP 388)
- context: DATABASE_compact.md (SP 251)
- stack: flask_compact.md (SP 773)

## Build directory changes
- app_server/books.py
- data/app.db-shm
- data/app.db-wal
- tests/test_foundation.py
- tests/test_list_books.py

## Pre-build acceptance observation
- RED: 70a29bef-dac8-5d27-8f5a-dfbb3f1e0c1b (FEATURE-ListBooks.md)
  intent: Books added earlier appear before books added later in the list response, and the ids are ascending.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "70a29bef-dac8-5d27-8f5a-dfbb3f1e0c1b.py", line 11, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 4dbed093-7a9f-5abb-9ab5-ebbad3257bcc (FEATURE-ListBooks.md)
  intent: The ids returned by the list route match the rows the store returns, in the same order, so the route neither drops nor reorders books.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "4dbed093-7a9f-5abb-9ab5-ebbad3257bcc.py", line 8, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 70a29bef-dac8-5d27-8f5a-dfbb3f1e0c1b (FEATURE-ListBooks.md)
  intent: Books added earlier appear before books added later in the list response, and the ids are ascending.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 4dbed093-7a9f-5abb-9ab5-ebbad3257bcc (FEATURE-ListBooks.md)
  intent: The ids returned by the list route match the rows the store returns, in the same order, so the route neither drops nor reorders books.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by inspecting the build directory and the staged test script.The working tree is clean and the app already has books, validation, and tests. Next I'll read the existing code to see what the list-books route needs.The add-book route and its tests are in place. Now I'll check the persistence `books.list` interface and the foundation tests before adding the GET route.The foundation test pins the registered endpoints to `books.add_book` only, so a new GET route will need that assertion updated. I'll check where else that pin appears and confirm the existing suite is green before changing anything.Baseline is 59 passing. I'll add the list route to the existing books blueprint, serializing only the three declared fields in store order.The route is in. Next I'll update the foundation pin so it allows the new endpoint, and correct the module docstring that still says "add a book" only.Now the tests. They follow the existing pattern: act through the HTTP client, read back through persistence, and clean up created rows in teardown. The empty-list case can't rely on a clean shared store, so I'll cover it with a store double that returns no rows.The last test's comment is muddled, so I'll tighten it before running.Next I'll run the full project suite through its declared runner, capturing the real exit status and not the output of `tail`.All 73 pass: the 59 existing tests plus 14 new ones. Next I'll run the staged `full_test.sh` gate, and execute the two declared acceptance checks from the spec against the live app, so I'm not relying on my own tests alone.Both declared checks pass and the staged gate is green. Last, I'll confirm the set of files I changed, with no stray artifacts in the repo.RESULT: SUCCESS

FILES CHANGED:
- app_server/books.py
- tests/test_foundation.py
- tests/test_list_books.py

SUMMARY:
Added `GET /books` to the existing `books_bp` blueprint (`list_books`). It opens the store through the generated `persistence` package, calls `db.books.list()`, and returns 200 with a JSON list of `{"id", "title", "author"}` in the store's ascending-id order. An empty store returns `[]`. The handler contains no business logic beyond serialization.

Checks run in this session, all in the build directory:
- `sh bin/test.sh` → exit 0, 73 passed (59 pre-existing + 14 new in `tests/test_list_books.py`).
- `sh sources/full_test.sh` (staged gate) → exit 0, 73 passed.
- Declared acceptance check `list-books-ascending-insertion-order` → PASS when run against the app.
- Declared acceptance check `list-books-matches-store-order` → PASS when run against the app.

Decisions you may want to review:
- `tests/test_foundation.py` pinned the registered endpoints to `books.add_book` only, which the new route would break. I widened that assertion to also allow `books.list_books`. This is a project test, not a declared acceptance check, so I did not weaken any declared assertion.
- The empty-list case is covered with a store double (monkeypatched `open_database`), since the shared store can't be guaranteed empty.
- I updated the `app_server/books.py` module docstring to mention listing.
- The `/books` DELETE → 405 test is an extra check beyond the spec, which declares no DELETE on that path.

I did not commit anything (per the build rules). No files outside the build directory were modified; the acceptance-check scripts were written to `/tmp`.
