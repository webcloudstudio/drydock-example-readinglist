# Evidence: Block 3 · Service (block-3)

- block type: block
- date: 2026-12-22
- resulting state: closed/verified
- story points (combined assembled cost): 8360
- execution id: 20261223.043704.913Z-17e24e27

## Stories built
- A reader adds a book with a title and an author. (book-add) [story]

## Acceptance tooling authorization
- FEATURE-BookAdd.md#662f8b3f-fba2-576d-b02f-399547e13e0b: python-package=flask; scope=test; authorization=existing Target environment
- FEATURE-BookAdd.md#39ab3938-162c-5e27-9891-b101743a7403: python-package=flask; scope=test; authorization=existing Target environment

## Reusable compacts
- ARCHITECTURE_compact.md
- DATABASE_compact.md

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 871)
- implements: FEATURE-BookAdd.md (SP 1049)
- context: ARCHITECTURE.md (SP 2209)
- context: DATABASE.md (SP 1928)
- stack: flask_compact.md (SP 773)

## Build directory changes
- .drydock-tests/.gitignore
- app_server/__init__.py
- app_server/config.py
- app_server/routes.py
- app_server/services.py
- app_server/templates/books.html
- tests/test_app_factory.py
- tests/test_book_add.py
- tests/test_config.py

## Pre-build acceptance observation
- RED: 662f8b3f-fba2-576d-b02f-399547e13e0b (FEATURE-BookAdd.md)
  intent: Submitting a title and an author stores the book, so the next list read shows both values.
  return code: 1
  stdout:
    404
  stderr:
    Traceback (most recent call last):
      File "662f8b3f-fba2-576d-b02f-399547e13e0b.py", line 8, in <module>
        assert submitted.status_code == 303
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 39ab3938-162c-5e27-9891-b101743a7403 (FEATURE-BookAdd.md)
  intent: A submitted book is read back from the store with the same title and author.
  return code: 1
  stdout:
    404
  stderr:
    Traceback (most recent call last):
      File "39ab3938-162c-5e27-9891-b101743a7403.py", line 9, in <module>
        assert submitted.status_code == 303
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 662f8b3f-fba2-576d-b02f-399547e13e0b (FEATURE-BookAdd.md)
  intent: Submitting a title and an author stores the book, so the next list read shows both values.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    303
- PASS: 39ab3938-162c-5e27-9891-b101743a7403 (FEATURE-BookAdd.md)
  intent: A submitted book is read back from the store with the same title and author.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    303

## Build summary
Before changing anything, I'll record the baseline test run.Baseline is 13 passing tests. The block needs `POST /books` (add), `GET /books` (the list read-back the acceptance criteria use), and the title/author validation from COMPASS. `DELETE` belongs to a different block, so I'll leave it out. Writing the config, service, and routes now.Now the application factory wires in settings and the blueprint.The existing `test_create_app_registers_no_routes_yet` asserts the block-1 state this step intentionally changes, so I'll update it to assert the new routes. Then I'll add tests for the new behavior.All 42 tests pass, and the scoring harness `sources/full_test.sh` exits 0. Next I'll run the two declared acceptance criteria for this block directly, since Drydock will run them too.The `-I` flag ignores `PYTHONPATH`, so I'll put the application root on `sys.path` inside the check scripts instead.Both declared criteria pass. Writing the reusable compacts and the decision record, then the closing result.

<reusable-compact filename="ARCHITECTURE.md">
Flask app `app_server`: `create_app() -> Flask` (settings from `load_settings()`, stores DSN in `app.config["DATABASE_DSN"]`, registers `books` blueprint; does not open or create schema). `app_server.testing.web_client()` -> Flask test client with TESTING on.
Settings (`app_server/config.py`): `DATABASE_URL` else `DATABASE_PATH` else `data/app.db`. Only this module reads them.
Routes: GET /books -> 200 HTML list in insertion order; POST /books (form `title`, `author`) -> 303 to /books, or 400 when a field is empty or whitespace-only (nothing stored); DELETE /books/{id} -> 204, or 404 when unknown (not yet implemented).
Layering: route -> service (`app_server/services.py`, no Flask) -> `db.books.<op>(...)`. Per-request store open via `persistence.open_database(dsn)`; never share connections across request threads.
Guardrails: routes hold no persistence code; app code never imports the SQL driver; no automatic dependency install; `bin/test.sh` exits with pytest's status.
</reusable-compact>

<reusable-compact filename="DATABASE.md">
Table `books`: id INTEGER PK (insertion-ordered), title TEXT NOT NULL, author TEXT NOT NULL.
Operations (`db.books.<op>`): `create(title=str, author=str) -> BookRecord(id,title,author)`; `list() -> list[BookRecord]` ordered by id asc; `delete(id=int) -> BooksDeleteOutput(id)`.
Generated package `persistence/`: `open_database(dsn) -> Database`, `initialize_database(dsn)` (explicit init only), `persistence.testing.db_session()` (rollback) and `committed_session()`. SQLite default; PostgreSQL via DSN.
</reusable-compact>

<blueprint-decisions>
[{"spec":"FEATURE-Book Add","severity":"Low","subject":"Validation placement and stored values","decision":"FEATURE-BookValidation.md is not in this block, so I enforced the COMPASS guardrail and ARCHITECTURE 400 contract on POST /books in the service layer. Titles and authors are stored stripped of surrounding whitespace. Is that acceptable, or should validation move to FEATURE-BookValidation on replan?"},{"spec":"ARCHITECTURE.md","severity":"Low","subject":"GET /books and DELETE scope","decision":"I implemented GET /books because the book-add read-back depends on it. DELETE /books/{id} belongs to the removal block and was not implemented here. Confirm this split holds on replan."},{"spec":"ARCHITECTURE.md","severity":"Low","subject":"Default store path resolution","decision":"The default data/app.db is resolved relative to the working directory, matching persistence/testing.py. It is not anchored to the application root. Confirm this is wanted for production launch."}]
</blueprint-decisions>

RESULT: SUCCESS

FILES CHANGED:
- app_server/__init__.py
- app_server/config.py
- app_server/routes.py
- app_server/services.py
- app_server/templates/books.html
- tests/test_app_factory.py
- tests/test_config.py
- tests/test_book_add.py

SUMMARY:
Implemented the book-add story. `POST /books` accepts `title` and `author` from a form, validates them, stores the book through `db.books.create`, and answers 303 to `/books`. Empty or whitespace-only fields answer 400 and store nothing. `GET /books` lists books in insertion order through a Jinja template with autoescaping. Settings resolve the store DSN from `DATABASE_URL`, then `DATABASE_PATH`, then `data/app.db`. Each request opens its own store connection.

Checks run in this environment:
- `sh bin/test.sh` → 42 passed, exit 0 (baseline before this step was 13 passed).
- `sh sources/full_test.sh` → 42 passed, exit 0.
- `sh -n bin/test.sh` → parses OK.
- Declared acceptance `book-add-stores-and-lists` run directly → 303 then 200 with title and author in the page, OK.
- Declared acceptance `book-add-round-trip` run directly → 303, then a stored row found through `db_session`, OK.

Changed an existing test: `test_create_app_registers_no_routes_yet` asserted the block-1 state with no routes. It is replaced by a test that checks `/books` GET and POST are registered. I did not commit anything.

BLOCKERS:
- None.
