<!-- drydock: generated README -->
# ReadingList

## Intent

A web application for a reader who keeps a list of books to read. It lets the reader add a book by title and author, view books in the order added, and remove a book. Its automated tests are part of the deliverable, and it must provide a POSIX-compatible test runner.

## What It Does

The reader adds a book by title and author. The book is stored and returned in the response.

Guards the reading list against empty titles and authors. Every submission passes through this
validation before it reaches storage.

The reader views the reading list. Books appear in insertion order, oldest first.

The reader removes a book. A removed book no longer appears in the list on the next read.

The application carries automated tests for each behavior: adding a book, listing books in the order added, removing a book, and rejecting an empty title or author. The suite runs with `pytest -q` from the application root.

The application provides `bin/test.sh` at the application root, a POSIX `sh` script that runs the complete automated test suite and exits with the suite's exit status. `sh bin/test.sh` exits zero only when every automated test passes.

The browser page for adding, viewing in insertion order, and removing books.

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
