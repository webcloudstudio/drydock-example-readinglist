# Evidence: Block 2 · Foundational (block-2)

- block type: block
- date: 2026-12-24
- resulting state: closed/verified
- story points (combined assembled cost): 18102
- execution id: -

## Stories built
- Provision the SQLite book store declared in DATABASE.md. (database) [story]

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 800)
- implements: DATABASE.md (SP 1965)
- context: ARCHITECTURE.md (SP 1851)
- stack: persistence.md (SP 7674)
- stack: sqlite.md (SP 4255)

## Pre-build acceptance observation
- RED: 0559ffc4-ced2-5bd8-8342-337e8b6ab154 (DATABASE.md)
  intent: Creating a book returns it with the submitted title and author, and a separate list read returns the same book with those values.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: 5a2cae4b-bb0e-5153-952b-f7bee7cc9e67 (DATABASE.md)
  intent: Books created in sequence appear in the list in the order they were created, asserted only on the rows this criterion owns.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: c8244059-588a-5e22-808a-1179fb41ea4c (DATABASE.md)
  intent: Deleting a book by id returns that id, and a later list read no longer contains the book; a repeat delete of the same id finds nothing.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.

## Post-build programmatic acceptance
- PASS: 0559ffc4-ced2-5bd8-8342-337e8b6ab154 (DATABASE.md)
  intent: Creating a book returns it with the submitted title and author, and a separate list read returns the same book with those values.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 5a2cae4b-bb0e-5153-952b-f7bee7cc9e67 (DATABASE.md)
  intent: Books created in sequence appear in the list in the order they were created, asserted only on the rows this criterion owns.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: c8244059-588a-5e22-808a-1179fb41ea4c (DATABASE.md)
  intent: Deleting a book by id returns that id, and a later list read no longer contains the book; a repeat delete of the same id finds nothing.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not requested
  return code: 0

## Build summary
(no summary returned)
