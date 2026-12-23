# Evidence: Block 7 · Service (block-7)

- block type: block
- date: 2026-12-22
- resulting state: closed/verified
- story points (combined assembled cost): 4546
- execution id: 20261223.033818.615Z-b62155b4

## Stories built
- Provide the browser page for adding, viewing, and removing books. (reading-list-screen) [story]

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 816)
- implements: SCREEN-ReadingList.md (SP 1374)
- stack: flask_compact.md (SP 773)

## Build directory changes
- app_server/__init__.py
- app_server/screen.py
- app_server/templates/reading_list.html
- data/app.db-shm
- data/app.db-wal
- tests/test_foundation.py
- tests/test_reading_list_screen.py

## Pre-build acceptance observation
- RED: bd57dd50-94bd-5522-aef6-d4b614861cda (SCREEN-ReadingList.md)
  intent: The root route serves an HTML page with status 200.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "bd57dd50-94bd-5522-aef6-d4b614861cda.py", line 5, in <module>
        assert page.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 6c471888-7668-5a11-9e13-ecb96ab01f5d (SCREEN-ReadingList.md)
  intent: A book the reader adds appears on the page after the page is loaded.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "6c471888-7668-5a11-9e13-ecb96ab01f5d.py", line 9, in <module>
        assert page.status_code == 200
               ^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: fe930907-e469-5ed8-b2eb-e5c5d5ff890f (SCREEN-ReadingList.md)
  intent: Two books added in sequence appear on the page with the earlier book first.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      first = 'Screen First Title'
      second = 'Screen Second Title'
      body = '<!doctype html>\n<html lang=en>\n<title>404 Not Found</title>\n<h1>Not Found</h1>\n<p>The requested URL was not found on the server. If you entered the URL manually please check your spelling and try again.</p>\n'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "fe930907-e469-5ed8-b2eb-e5c5d5ff890f.py", line 11, in <module>
        assert body.index(first) < body.index(second)
               ^^^^^^^^^^^^^^^^^
    ValueError: substring not found
- GREEN (prepassed): 937d32fa-675c-5e94-8833-35b6956ac42b (SCREEN-ReadingList.md)
  intent: A submission with an empty title is rejected with status 400, which the page reports as an error.
  return code: 0

## Post-build programmatic acceptance
- PASS: bd57dd50-94bd-5522-aef6-d4b614861cda (SCREEN-ReadingList.md)
  intent: The root route serves an HTML page with status 200.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 6c471888-7668-5a11-9e13-ecb96ab01f5d (SCREEN-ReadingList.md)
  intent: A book the reader adds appears on the page after the page is loaded.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: fe930907-e469-5ed8-b2eb-e5c5d5ff890f (SCREEN-ReadingList.md)
  intent: Two books added in sequence appear on the page with the earlier book first.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 937d32fa-675c-5e94-8833-35b6956ac42b (SCREEN-ReadingList.md)
  intent: A submission with an empty title is rejected with status 400, which the page reports as an error.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by inspecting the build directory and the existing application files.Now the existing application code, so I build on what's there rather than guessing at it.The existing routes, validation, and tests are clear. One thing to note: `test_create_app_registers_only_the_book_routes` pins the set of allowed endpoints, so adding `GET /` will need that allowance updated. Before changing anything, I'll get a baseline test run and check whether Node is available to syntax-check the page script.Baseline is green: 92 passed. Now I'll write the page. The server renders the current list into the HTML, so the declared acceptance checks (which read `GET /` as HTML) pass. A small embedded script then handles add, remove, and re-loading through `/books`, and it writes all book text with `textContent` so titles are never parsed as markup.Next, the template. Every book value goes through Jinja's autoescaping, and the script only uses `textContent` and `createElement`.Now I'll register the blueprint in the application factory.The foundation test pins the route set, so I'll extend its allowed endpoints to include the new page route. The rest of that assertion stays as it is.Next, the tests for the page. Each one reads the page back and parses the HTML with the standard library's `HTMLParser`, so assertions compare structured values (ordered book ids, titles, control attributes) rather than substrings. Books are created and cleaned up through the same fixture pattern the other feature tests use.One test I just wrote is wrong: `test_removing_the_only_book_returns_the_page_to_empty_state` doesn't actually remove anything. It duplicates the empty-list test. I'll replace it with a real add-then-remove round trip against the store.Now I'll run the new page tests and then the full project suite.Full suite is green: 111 passed (92 existing + 19 new). Next I'll run the four declared acceptance checks from the SCREEN spec verbatim, and syntax-check the embedded script with Node. The check scripts go in a separate temp directory, not the application.The `-I` flag ignores `PYTHONPATH`, so the import failed. The temp directory holds only my own script, so dropping `-I` is safe here.All four declared checks pass. Last, I'll confirm which files changed in the working tree.The Reading List page is built at `GET /`. The full project suite passes (111 tests: 92 existing plus 19 new), and the four declared SCREEN acceptance checks pass when run verbatim. I did not run the page in a real browser, so the in-page add, remove, and error-display behavior is verified only by syntax check and by the server-side tests.

**What I built**
- **`app_server/screen.py`**: a `screen` blueprint with `GET /`. It reads the store in insertion order and renders the template.
- **`app_server/templates/reading_list.html`**: the page. It has a title and author form, an error region beside the form, the ordered book list with a Remove button per row, and plain CSS embedded in the page. Titles and authors go through Jinja autoescaping, and the script writes them with `textContent`.
- **`app_server/__init__.py`**: registers the new blueprint.
- **`tests/test_reading_list_screen.py`**: 19 tests. They parse the HTML into structured values (ordered row ids, titles, controls) and compare them with stored rows. They cover the empty, one-book, and many-book cases, escaping, and rejected adds leaving the page unchanged.
- **`tests/test_foundation.py`**: I added `screen.reading_list` to the allowed-endpoints set in `test_create_app_registers_only_the_book_routes`. That test pins the route set, and the new page is a declared route. Its other assertions are unchanged.

**Choices I made**
- The server renders the current list into the HTML, and the embedded script handles add, remove, and reload through `POST /books`, `DELETE /books/{id}`, and `GET /books`. The declared acceptance checks read `GET /` as HTML, so the list has to be present without script. The spec's interaction flow is kept.
- Without JavaScript, the page still shows the books, but Add and Remove do nothing.

**Things to know**
- The four acceptance check runs left three test books in the configured store (`Screen Visible Title`, `Screen First Title`, `Screen Second Title`). I did not delete them, since they were created outside the test fixtures and cleanup is your call.
- The `sources/full_test.sh` staged asset was not touched.
- No Git commands were run.

<blueprint-decisions>
[{"spec":"SCREEN-ReadingList.md","severity":"Low","subject":"How the page gets its book list and handles interactions","decision":"The server renders the current list into the HTML so the page shows books without script and the declared acceptance checks pass. An embedded script then handles add, remove, and reload through the JSON book routes, writing all book text with textContent. Is that acceptable, or should the page render only through the script?"}]
</blueprint-decisions>

RESULT: SUCCESS

FILES CHANGED:
- app_server/__init__.py
- app_server/screen.py
- app_server/templates/reading_list.html
- tests/test_reading_list_screen.py
- tests/test_foundation.py

SUMMARY:
Built the Reading List page at GET / (SCREEN-ReadingList.md). The page has a title/author form with an error region, the ordered book list rendered server-side, a Remove control per row, and an embedded script that calls POST /books, DELETE /books/{id}, and GET /books. Checks run: `sh bin/test.sh` → 111 passed (92 existing, 19 new in test_reading_list_screen.py). The four declared SCREEN acceptance checks pass when run verbatim. The embedded script passes `node --check`. Not run: the page in a real browser. The four acceptance runs left three test books in the configured store.

BLOCKERS:
- None.
