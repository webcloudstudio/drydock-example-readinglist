---
drydock_blueprint_id: aaa42ea9-09ec-410b-8b2f-320a3a8f3c2d
drydock_core_id: aaa42ea9-09ec-410b-8b2f-320a3a8f3c2d
---
# FEATURE: Book Validation

| Field       | Value |
|-------------|-------|
| Version     | 20261222 V1 |
| Description | Rejects a book submission whose title or author is empty, after trimming surrounding whitespace. |

## Purpose

Guards the reading list against empty titles and authors. Every submission passes through this
validation before it reaches storage.

## Interface

Module: `app_server/validation.py`

- `validate_book(title, author) -> tuple[str, str]` returns the accepted title and author with
  surrounding whitespace removed.
- An empty or whitespace-only title or author raises `BookValidationError`. Its message names the
  empty field, `title` or `author`.
- `BookValidationError` is a subclass of `ValueError`.

## Behavior

1. Strip surrounding whitespace from `title` and `author`.
2. If `title` is empty after stripping, raise `BookValidationError` naming `title`.
3. If `author` is empty after stripping, raise `BookValidationError` naming `author`.
4. Otherwise return the stripped pair.

## Database Interface

- None — persistence is owned by FEATURE-AddBook.md.

## Programmatic Acceptance

=== AC validation-trims-and-accepts ===
Intent: A title and author padded with surrounding spaces are returned with the padding removed.

from app_server.validation import validate_book

bare_title = "Dune"
bare_author = "Frank Herbert"
title = f"  {bare_title}  "
author = f"  {bare_author}  "
result_title, result_author = validate_book(title, author)
assert result_title == bare_title
assert result_author == bare_author
=== END AC validation-trims-and-accepts ===

=== AC validation-rejects-empty-title ===
Intent: An empty title is rejected with a validation error whose message names the title field.

from app_server.validation import validate_book, BookValidationError

raised = None
try:
    validate_book("", "Frank Herbert")
except BookValidationError as error:
    raised = error
assert raised is not None
assert "title" in str(raised)
=== END AC validation-rejects-empty-title ===

=== AC validation-rejects-empty-author ===
Intent: An empty author is rejected with a validation error whose message names the author field.

from app_server.validation import validate_book, BookValidationError

raised = None
try:
    validate_book("Dune", "")
except BookValidationError as error:
    raised = error
assert raised is not None
assert "author" in str(raised)
=== END AC validation-rejects-empty-author ===

=== AC validation-rejects-whitespace-title ===
Intent: A title made only of whitespace is treated as empty and rejected, naming the title field.

from app_server.validation import validate_book, BookValidationError

raised = None
try:
    validate_book("   ", "Frank Herbert")
except BookValidationError as error:
    raised = error
assert raised is not None
assert "title" in str(raised)
=== END AC validation-rejects-whitespace-title ===

## User Acceptance

- None.

## Guardrails

- Never accept an empty title or an empty author; reject with a message that names the empty field.
- Whitespace-only values count as empty.
- Validation never reorders, merges, or drops submissions.
