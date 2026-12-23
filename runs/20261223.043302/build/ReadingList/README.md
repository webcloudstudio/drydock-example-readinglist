<!-- drydock: generated README -->
# ReadingList

## Intent

A small web application that lets a reader keep a list of books to read. The reader adds a book with a title and author, views books in the order added, and removes books. The product exists so a reader can track reading intentions simply, with every behavior covered by automated tests and a POSIX shell runner that gates delivery.

## What It Does

Provide the application's automated test suite for the four reading list behaviors. The suite
lives in `tests/test_reading_list_behaviors.py` at the application root. The builder writes each
test against the delivered HTTP routes through the `web_client` fixture, which is the client
published by `app_server.testing.web_client()`. Each behavior has at least one test:

- adding a book with a title and an author (`POST /books`)
- listing books in the order they were added (`GET /books`)
- removing a book (`DELETE /books/{id}`)
- rejecting an empty title or author (`POST /books`)

Tests run through the language foundation's `pytest -q` and do not depend on one another's
residue. Each test creates the books it asserts on.

A reader submits a title and an author. The application stores the book, and the book appears in the
list on the next read.

A reader views every stored book in the order it was added.

A reader removes a book by its identifier. A later list omits that book and keeps the order of the
remaining books.

A submission whose title or author is empty or whitespace-only is rejected. The response names the
empty field, and the book is not stored.

Provide the terminal verification gate for the reading list. The application provides a
POSIX-compatible `bin/test.sh` at the application root that runs the complete automated test suite
with `pytest -q` inside `.venv`, and returns pytest's exit status. This story is the last story in
the build order and runs after every implementation story and the automated tests story.

The scoring entry point `sources/full_test.sh` dispatches to `bin/test.sh` from the application
root. Its exit code and output are preserved as build evidence, which is the single gate for
st-001.

## Setup and Running

**Before first run:**

- Confirm the repository has the expected remote with `git remote -v`; add `origin` if the startup guard requires it.
- Run `git status --short` and commit or intentionally stash local changes before deployment-oriented runs.

**Install dependencies:**

```bash
uv sync
```

## Verification

```bash
bash bin/test.sh
```

## Next Steps

- Complete the first-run checks above.
- Run `bash bin/test.sh` before making release or deployment changes.
