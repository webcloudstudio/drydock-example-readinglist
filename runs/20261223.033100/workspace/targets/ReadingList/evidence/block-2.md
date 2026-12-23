# Evidence: Block 2 · Foundational (block-2)

- block type: block
- date: 2026-12-22
- resulting state: closed/verified
- story points (combined assembled cost): 16210
- execution id: -

## Stories built
- Provide the declared persistence contract for books, using the SQLite engine. (database) [story]

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 816)
- implements: DATABASE.md (SP 1886)
- stack: persistence.md (SP 7674)
- stack: sqlite.md (SP 4255)

## Pre-build acceptance observation
- RED: 2bd6c42a-8e8c-59ea-acf6-b2fe6e1cec75 (DATABASE.md)
  intent: Creating a book stores it, and a later list read returns the same title and author for that book.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: aff9f512-6b61-5b42-a5f3-cc9575123a0e (DATABASE.md)
  intent: Books listed later appear in the order they were created, so an earlier book precedes a later one.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: 47aecdc4-fe3b-557d-9b5f-da0ccf544051 (DATABASE.md)
  intent: Deleting a book by id removes it from later list reads, and deleting it again reports that nothing matched.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.

## Post-build programmatic acceptance
- PASS: 2bd6c42a-8e8c-59ea-acf6-b2fe6e1cec75 (DATABASE.md)
  intent: Creating a book stores it, and a later list read returns the same title and author for that book.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: aff9f512-6b61-5b42-a5f3-cc9575123a0e (DATABASE.md)
  intent: Books listed later appear in the order they were created, so an earlier book precedes a later one.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 47aecdc4-fe3b-557d-9b5f-da0ccf544051 (DATABASE.md)
  intent: Deleting a book by id removes it from later list reads, and deleting it again reports that nothing matched.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not requested
  return code: 0

## Build summary
(no summary returned)
