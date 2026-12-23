# Evidence: Block 3 · Service (block-3)

- block type: block
- date: 2026-12-22
- resulting state: closed/verified
- story points (combined assembled cost): 7283
- execution id: 20261223.033506.623Z-49faebbe

## Stories built
- Reject a book submission whose title or author is empty. (book-validation) [story]

## Reusable compacts
- ARCHITECTURE_compact.md
- DATABASE_compact.md

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 816)
- implements: FEATURE-BookValidation.md (SP 1245)
- context: ARCHITECTURE.md (SP 1760)
- context: DATABASE.md (SP 1886)

## Build directory changes
- .drydock-tests/.gitignore
- app_server/validation.py
- tests/test_validation.py

## Pre-build acceptance observation
- RED: 00c8be8a-d70d-57e9-ad7c-dabc9e86471a (FEATURE-BookValidation.md)
  intent: A title and author padded with surrounding spaces are returned with the padding removed.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "00c8be8a-d70d-57e9-ad7c-dabc9e86471a.py", line 1, in <module>
        from app_server.validation import validate_book
    ModuleNotFoundError: No module named 'app_server.validation'
- RED: c5eab6a5-0baa-583e-bb68-1377c6eb47c7 (FEATURE-BookValidation.md)
  intent: An empty title is rejected with a validation error whose message names the title field.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "c5eab6a5-0baa-583e-bb68-1377c6eb47c7.py", line 1, in <module>
        from app_server.validation import validate_book, BookValidationError
    ModuleNotFoundError: No module named 'app_server.validation'
- RED: c83a3460-b82e-5842-a964-b7f3c2c4a83d (FEATURE-BookValidation.md)
  intent: An empty author is rejected with a validation error whose message names the author field.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "c83a3460-b82e-5842-a964-b7f3c2c4a83d.py", line 1, in <module>
        from app_server.validation import validate_book, BookValidationError
    ModuleNotFoundError: No module named 'app_server.validation'
- RED: 32881e86-fce9-534f-899d-b3600a8a6c88 (FEATURE-BookValidation.md)
  intent: A title made only of whitespace is treated as empty and rejected, naming the title field.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "32881e86-fce9-534f-899d-b3600a8a6c88.py", line 1, in <module>
        from app_server.validation import validate_book, BookValidationError
    ModuleNotFoundError: No module named 'app_server.validation'

## Post-build programmatic acceptance
- PASS: 00c8be8a-d70d-57e9-ad7c-dabc9e86471a (FEATURE-BookValidation.md)
  intent: A title and author padded with surrounding spaces are returned with the padding removed.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c5eab6a5-0baa-583e-bb68-1377c6eb47c7 (FEATURE-BookValidation.md)
  intent: An empty title is rejected with a validation error whose message names the title field.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c83a3460-b82e-5842-a964-b7f3c2c4a83d (FEATURE-BookValidation.md)
  intent: An empty author is rejected with a validation error whose message names the author field.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 32881e86-fce9-534f-899d-b3600a8a6c88 (FEATURE-BookValidation.md)
  intent: A title made only of whitespace is treated as empty and rejected, naming the title field.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
Only the foundation exists so far; `app_server/validation.py` is missing. Let me get a baseline test run before editing.Baseline is green (16 passed). Now I'll write the validation module per the FEATURE spec.I'll add a structured `field` attribute so my own tests can assert the failing field without matching message wording. The declared criteria still check the message text.Now the full suite through the project runner and the staged scoring entry point.All 37 pass. I'll also run the three declared acceptance snippets verbatim, since they are the Definition of Done.Importing `app_server` runs the environment check, so I'll use the project's `.venv` interpreter for this run.Both checks pass. Emitting the advisory compacts and the decision record, then the closing result.

<reusable-compact filename="ARCHITECTURE.md">
- Flask app: `app_server/__init__.py` `create_app() -> Flask`; `app_server/testing.py` `web_client() -> werkzeug Client`. Startup calls `require_environment(("flask","werkzeug"))` before third-party imports; never installs deps.
- Modules: `app_server/validation.py` (validation; stdlib only) · `app_server/books.py` (`books_bp`: `POST /books`, `GET /books`, `DELETE /books/<id>`; uses validation + `persistence` only) · `app_server/pages.py` (`GET /`; service calls only).
- Persistence: only generated `persistence/` reaches store. Caller uses `db.books.create|list|delete`. DSN: `DATABASE_URL`, else `DATABASE_PATH`, else `data/app.db`.
- Books listed in insertion order (ascending id); no route reorders.
- Empty title/author rejection lives in `validation.py` and the add-book route, not persistence.
- No config keys, file stores, or external services.
</reusable-compact>

<reusable-compact filename="DATABASE.md">
- `books` table: `id INTEGER PK autoincrement` (insertion order), `title TEXT NOT NULL`, `author TEXT NOT NULL`.
- `books.create(title: str, author: str) -> BookRow` (write; stores values exactly as given).
- `books.list() -> list[BookRow]` (read; no filters; order `id` asc).
- `books.delete(id: int) -> BookDeleteOutput{id}` (write; match by id; returns None when nothing matched).
- `BookRow{id:int, title:str, author:str}`.
- Persistence does not validate empty fields; that belongs to the calling story.
</reusable-compact>

<blueprint-decisions>
[{"spec":"FEATURE-BookValidation.md","severity":"Low","subject":"Error shape for BookValidationError","decision":"The spec requires a message naming the empty field and a ValueError subclass. I also gave the exception a structured `field` attribute ('title' or 'author') so tests can assert the failing field without matching message wording. The message is exactly '<field> must not be empty'. When both fields are empty, title is reported first. Is that acceptable?"}]
</blueprint-decisions>

RESULT: SUCCESS

FILES CHANGED:
- app_server/validation.py
- tests/test_validation.py

SUMMARY:
Implemented `validate_book(title, author) -> tuple[str, str]` in `app_server/validation.py`. It strips surrounding whitespace, rejects empty or whitespace-only title or author with `BookValidationError` (a `ValueError` subclass), and names the empty field in the message. `title` is checked first. The exception carries a `field` attribute.

Added `tests/test_validation.py` with 21 tests covering trimming, empty and whitespace-only rejection for each field, error type, messages, boundaries (single character, long values, non-breaking space), and idempotence.

Checks run:
- `sh bin/test.sh` from the application root: 37 passed (16 existing foundation tests + 21 new), exit 0.
- `sh sources/full_test.sh`: 37 passed, exit 0.
- The three declared book-validation acceptance snippets, run verbatim with the project `.venv` Python: passed, exit 0.

I did not modify `sources/`, the protected Drydock artifacts, or git history. The new files are untracked, and nothing was staged or committed.
