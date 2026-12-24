<!-- drydock: generated README -->
# ReadingList

## Intent

A web application that keeps a reader's list of books to read. A reader adds a book with a title and author, views books in the order added, and removes a book. The product exists so a reader can track what they intend to read, with every behavior covered by automated tests.

## What It Does

Provide the automated pytest suite for the Reading List application. Each behavior story owns its own acceptance criteria; this feature assembles the project's pytest suite so that every behavior has test coverage that runs through `pytest -q`.

A reader submits a title and an author so the book is stored on the reading list. The route calls the book service, which stores the book through `db.books.create`.

Show the reading list. Books are presented in insertion order, which is ascending `id` because the store assigns ids sequentially.

Remove a book from the reading list. A removed book is absent from every subsequent `GET /books`.

Reject an empty title or author on `POST /books` with a clear error, so the reader learns why the book was not added. The rejected submission is never stored.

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
