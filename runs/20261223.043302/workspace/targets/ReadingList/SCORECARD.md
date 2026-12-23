# Scorecard: ReadingList

## Specification

> **NOT YET RUN**
> drydock score spec ReadingList

## Acceptance

> **PASSED**
> drydock score ac ReadingList · 2026-12-23T04:40:53.611+00:00

PASS 13   FAIL 0   UNVERIFIED 0   PREPASSED 6   (19 AC total)

## Build

> **RECORDED**
> drydock score build ReadingList

Blocks: 7   Repaired: 0   Failed: 0
Tokens: 1,837,826 (cached 1,785,543, output 52,177)   Cache hit rate: 100.0%

## Release

> **RELEASED**
> drydock score release ReadingList · 2026-12-23T04:41:10.550+00:00

- Verdict: PASSED

ReadingList: PASSED — 6 of 6

  st-001  MET       bin/test.sh:1-19 is a /bin/sh script that execs pytest -q with exit status propagated; governed_gate full: return_code 0, stdout '74 passed in 0.70s'; sources/full_test.sh:17 execs sh bin/test.sh
  st-002  MET       app_server/routes.py:27-37 POST /books calls services.add_book then redirects 303; app_server/services.py:add_book calls db.books.create with stripped values; app_server/templates/books.html:15 loops over books; tests/test_reading_list_behaviors.py test_add_book_stores_title_and_author_as_submitted and test_added_book_is_shown_on_list_page; governed gate: 74 passed
  st-003  MET       app_server/services.py:list_books docstring and body: 'in the order it was added (ascending id)'; tests/test_reading_list_behaviors.py test_list_returns_books_in_the_order_they_were_added and test_list_page_shows_earlier_added_book_before_later_one; tests/test_book_add.py test_list_books_returns_books_in_order_added; governed gate: 74 passed
  st-004  MET       app_server/routes.py:45-52 DELETE returns 204 on removal and 404 when not found; app_server/services.py:remove_book deletes by id; tests/test_reading_list_behaviors.py test_removed_book_is_no_longer_stored and test_remove_leaves_other_books_in_order; tests/test_book_remove.py test_remove_book_returns_true_and_row_is_gone; governed gate: 74 passed
  st-005  MET       app_server/services.py:validate_book raises BookValidationError('title') or ('author'); app_server/routes.py:34-35 returns f'{exc.field} is required', 400; tests/test_reading_list_behaviors.py test_empty_title_is_rejected_with_400, test_empty_author_is_rejected_with_400, test_rejected_empty_title_stores_nothing; governed gate: 74 passed
  st-006  MET       tests/test_reading_list_behaviors.py has sections for add, list-in-order, remove, and empty-field rejection; tests/test_book_add.py and tests/test_book_remove.py cover the same behaviors at service and route level; governed gate: 74 passed, return_code 0

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| st-001 | technical | The application shall provide a POSIX-compatible bin/test.sh that exits zero when every automated test passes. | MET | bin/test.sh:1-19 is a /bin/sh script that execs pytest -q with exit status propagated; governed_gate full: return_code 0, stdout '74 passed in 0.70s'; sources/full_test.sh:17 execs sh bin/test.sh |
| st-002 | behavioral | When a reader submits a title and an author, the application shall store the book and show it in the list. | MET | app_server/routes.py:27-37 POST /books calls services.add_book then redirects 303; app_server/services.py:add_book calls db.books.create with stripped values; app_server/templates/books.html:15 loops over books; tests/test_reading_list_behaviors.py test_add_book_stores_title_and_author_as_submitted and test_added_book_is_shown_on_list_page; governed gate: 74 passed |
| st-003 | behavioral | The application shall present books in the order they were added. | MET | app_server/services.py:list_books docstring and body: 'in the order it was added (ascending id)'; tests/test_reading_list_behaviors.py test_list_returns_books_in_the_order_they_were_added and test_list_page_shows_earlier_added_book_before_later_one; tests/test_book_add.py test_list_books_returns_books_in_order_added; governed gate: 74 passed |
| st-004 | behavioral | When a reader removes a book, the application shall omit it from the list on the next read. | MET | app_server/routes.py:45-52 DELETE returns 204 on removal and 404 when not found; app_server/services.py:remove_book deletes by id; tests/test_reading_list_behaviors.py test_removed_book_is_no_longer_stored and test_remove_leaves_other_books_in_order; tests/test_book_remove.py test_remove_book_returns_true_and_row_is_gone; governed gate: 74 passed |
| st-005 | behavioral | If a submission carries an empty title or an empty author, then the application shall reject it and report the reason. | MET | app_server/services.py:validate_book raises BookValidationError('title') or ('author'); app_server/routes.py:34-35 returns f'{exc.field} is required', 400; tests/test_reading_list_behaviors.py test_empty_title_is_rejected_with_400, test_empty_author_is_rejected_with_400, test_rejected_empty_title_stores_nothing; governed gate: 74 passed |
| st-006 | technical | The application shall carry automated tests for adding a book, listing books in the order added, removing a book, rejecting an empty title or author | MET | tests/test_reading_list_behaviors.py has sections for add, list-in-order, remove, and empty-field rejection; tests/test_book_add.py and tests/test_book_remove.py cover the same behaviors at service and route level; governed gate: 74 passed, return_code 0 |

**Ranked improvements:**
1. Add an explicit test that a removed book disappears from the rendered GET /books page, not only from the store; st-004 is currently met by inference from the store read.
2. Add an assertion on the rejection message text in the empty-field route tests; the reason 'title is required' is produced by the code but no test pins its wording.
3. The .venv must exist for bin/test.sh to run; document it in README or make bin/test.sh fail with the same guidance it already prints, so a fresh clone is not silently unrunnable.

**Material decisions:**

- Authoritative test runner — 
- Rejection response contract — 
- Identifiers are not reused — 
