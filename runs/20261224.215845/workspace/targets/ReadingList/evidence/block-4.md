# Evidence: Block 4 · Service (block-4)

- block type: block
- date: 2026-12-24
- resulting state: closed/verified
- story points (combined assembled cost): 9800
- execution id: 20261224.220358.573Z-72755cdc

## Stories built
- Reject a submission whose title or author is empty, reporting the reason. (book-reject-empty) [story]
- Show the reading list in the order books were added. (book-list) [story]

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 800)
- implements: FEATURE-BookValidation.md (SP 1609)
- context: ARCHITECTURE.md (SP 1851)
- context: DATABASE.md (SP 1965)
- stack: flask_compact.md (SP 773)
- implements: FEATURE-BookList.md (SP 1226)

## Build directory changes
- app_server/routes.py
- app_server/services.py
- data/app.db-shm
- data/app.db-wal
- tests/test_book_entry.py
- tests/test_book_list.py
- tests/test_book_validation.py
- tests/test_foundation.py

## Pre-build acceptance observation
- RED: 84798d5c-f781-586c-a2fc-411da210ffb9 (FEATURE-BookValidation.md)
  intent: A submission with an empty title is rejected with status 400, a non-empty error field, and no stored book.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "84798d5c-f781-586c-a2fc-411da210ffb9.py", line 10, in <module>
        assert response.status_code == 400
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 22200ef6-e240-5995-b8fd-d9cd7a6227f3 (FEATURE-BookValidation.md)
  intent: A submission with an empty author is rejected with status 400, a non-empty error field, and no stored book.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "22200ef6-e240-5995-b8fd-d9cd7a6227f3.py", line 10, in <module>
        assert response.status_code == 400
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: d77b2e42-41f3-5ba6-aaee-35a2d624f5c1 (FEATURE-BookValidation.md)
  intent: A submission whose author is only whitespace is rejected with status 400 and is not stored.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "d77b2e42-41f3-5ba6-aaee-35a2d624f5c1.py", line 10, in <module>
        assert response.status_code == 400
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 84f9820d-10b8-52fc-91ae-b60c6f0a05b8 (FEATURE-BookValidation.md)
  intent: A submission with a non-empty title and author is still accepted with status 201, so validation never rejects a valid submission.
  return code: 0
- RED: 2b6acef8-9d9d-5099-b835-bcea50247efc (FEATURE-BookList.md)
  intent: GET /books responds 200 with a JSON array.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "2b6acef8-9d9d-5099-b835-bcea50247efc.py", line 5, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 2ec70fab-3876-5312-bbad-87461a03df31 (FEATURE-BookList.md)
  intent: Two books added in sequence appear in GET /books in the order they were added, and the full list is in ascending id order.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "2ec70fab-3876-5312-bbad-87461a03df31.py", line 15, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 0f5baa37-9986-53a9-a2d1-fd877fe0f766 (FEATURE-BookList.md)
  intent: A book in GET /books carries the title and author it was stored with.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "0f5baa37-9986-53a9-a2d1-fd877fe0f766.py", line 10, in <module>
        assert response.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 84798d5c-f781-586c-a2fc-411da210ffb9 (FEATURE-BookValidation.md)
  intent: A submission with an empty title is rejected with status 400, a non-empty error field, and no stored book.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 22200ef6-e240-5995-b8fd-d9cd7a6227f3 (FEATURE-BookValidation.md)
  intent: A submission with an empty author is rejected with status 400, a non-empty error field, and no stored book.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: d77b2e42-41f3-5ba6-aaee-35a2d624f5c1 (FEATURE-BookValidation.md)
  intent: A submission whose author is only whitespace is rejected with status 400 and is not stored.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 84f9820d-10b8-52fc-91ae-b60c6f0a05b8 (FEATURE-BookValidation.md)
  intent: A submission with a non-empty title and author is still accepted with status 201, so validation never rejects a valid submission.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 2b6acef8-9d9d-5099-b835-bcea50247efc (FEATURE-BookList.md)
  intent: GET /books responds 200 with a JSON array.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 2ec70fab-3876-5312-bbad-87461a03df31 (FEATURE-BookList.md)
  intent: Two books added in sequence appear in GET /books in the order they were added, and the full list is in ascending id order.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 0f5baa37-9986-53a9-a2d1-fd877fe0f766 (FEATURE-BookList.md)
  intent: A book in GET /books carries the title and author it was stored with.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
The block adds two things on top of the existing `POST /books`: rejection of empty title or author (400 with an `error` field, nothing stored), and a `GET /books` that returns rows in insertion order. The store's `books.list` already orders by ascending `id`, and the current suite passes (30 tests). I'll put the validation in the service layer, since the service is Flask-free, and keep the routes thin.Now the tests. Each one acts on the system and reads state back, using the same cleanup pattern as `test_book_entry.py`.I'm removing one test I just wrote. It deletes every row in the store, which goes against the rule about not deleting unrelated records, and it adds nothing the ordering tests don't already cover.Two existing tests fail, and both come from how Flask reports routes, not from the new behavior. Flask creates one rule per method when `/books` has both GET and POST, so the test's `dict` keyed by path keeps only the last rule and the sorted-list comparison sees `/books` twice. I'll make both tests compare unique paths and merge methods per path. Their intent (POST is registered on `/books`; no extra paths) stays the same.All 60 tests pass and the staged `full_test.sh` exits 0. Next I'll run the declared acceptance assertions for these two features directly, so I'm not relying only on my own tests.All declared checks pass. I wrote a scratch script and store under `/tmp`, which is outside the authorized build directory, so I'll remove it now.Block 4 is built and `sh bin/test.sh` passes: 60 tests, exit 0. The staged `sources/full_test.sh` also exits 0. I ran the declared acceptance assertions for both stories directly, and they pass.

- **Rejection:** `POST /books` returns 400 with a non-empty `error` string when the title or author is missing, empty, or whitespace-only. The check runs in the service before `db.books.create`, so a rejected submission is never stored.
- **Listing:** `GET /books` returns 200 with a JSON array of `{id, title, author}`. Order is the store's ascending `id`, which is insertion order.

Two existing tests needed a change. Flask now registers two rules for `/books` (GET and POST), so the old path-keyed `dict` and sorted-list checks broke. I changed them to compare unique paths and merge methods per path. Their intent is unchanged, and I did not touch any declared acceptance assertion.

Choices I made:
- Values are trimmed only for the emptiness check. They are stored exactly as submitted, which matches the DATABASE guardrail.
- A non-string title or author (for example `42`) is also rejected with 400, since the spec doesn't cover it.
- I did not produce the optional reusable compacts for ARCHITECTURE.md or DATABASE.md.

RESULT: SUCCESS

FILES CHANGED:
- app_server/services.py
- app_server/routes.py
- tests/test_book_entry.py
- tests/test_foundation.py
- tests/test_book_validation.py
- tests/test_book_list.py

SUMMARY:
Added `BookValidationError` and `validate_book` to the service layer. `create_book` validates before storing. `POST /books` maps a rejection to 400 `{"error": reason}`. Added `list_books` and a `GET /books` route returning the rows in store order. Added 33 tests for the validation and list behavior (route and service levels), and adjusted two existing route-registration tests for the GET/POST rule split. Checks run: `sh bin/test.sh` → 60 passed, exit 0; `sh sources/full_test.sh` → exit 0; `sh -n bin/test.sh` → OK; declared ACs for book-validation (4) and book-list (2) run manually against a throwaway store → all pass.

<blueprint-decisions>
[{"spec":"FEATURE-BookValidation.md","severity":"Low","subject":"Non-string title or author","decision":"The spec covers empty, whitespace-only, and missing values. I also reject non-string values (for example 42) with 400 and reason 'must be a string', because they are not valid submissions. Is that acceptable, or should non-strings be coerced or handled differently on replan?"}]
</blueprint-decisions>
