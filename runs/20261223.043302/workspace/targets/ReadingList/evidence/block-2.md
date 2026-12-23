# Evidence: Block 2 · Foundational (block-2)

- block type: block
- date: 2026-12-22
- resulting state: closed/verified
- story points (combined assembled cost): 18506
- execution id: -

## Stories built
- Provide the SQLite persistence layer for the reading list. (database) [story]

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 871)
- implements: DATABASE.md (SP 1928)
- context: ARCHITECTURE.md (SP 2209)
- stack: persistence.md (SP 7674)
- stack: sqlite.md (SP 4255)

## Pre-build acceptance observation
- RED: a4c38434-24ee-53e4-a438-4fc7a91cfc25 (DATABASE.md)
  intent: Creating a book stores its title and author and returns the stored row, which the list then shows with the same values.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: 78326d06-9b46-5cf9-9dfd-86d4ccf4c06c (DATABASE.md)
  intent: Listing books returns the books created by the criterion in ascending id order, matching the order they were added.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: 192888b4-2495-5194-bd00-ba48b4cb883e (DATABASE.md)
  intent: Deleting a book by id returns the removed id, and a later list no longer contains that book.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.

## Post-build programmatic acceptance
- PASS: a4c38434-24ee-53e4-a438-4fc7a91cfc25 (DATABASE.md)
  intent: Creating a book stores its title and author and returns the stored row, which the list then shows with the same values.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 78326d06-9b46-5cf9-9dfd-86d4ccf4c06c (DATABASE.md)
  intent: Listing books returns the books created by the criterion in ascending id order, matching the order they were added.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 192888b4-2495-5194-bd00-ba48b4cb883e (DATABASE.md)
  intent: Deleting a book by id returns the removed id, and a later list no longer contains that book.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not requested
  return code: 0

## Build summary
(no summary returned)
