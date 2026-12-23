# Evidence: Block 8 · Feature (block-8)

- block type: block
- date: 2026-12-22
- resulting state: closed/verified
- story points (combined assembled cost): 4418
- execution id: -

## Stories built
- Provide automated tests covering adding, listing in order, removing, and rejecting empty fields. (test-coverage) [story]

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 816)
- implements: FEATURE-TestCoverage.md (SP 1392)
- context: ARCHITECTURE_compact.md (SP 388)
- context: DATABASE_compact.md (SP 251)

## Pre-build acceptance observation
- GREEN (prepassed): 4efca10a-0d03-51a6-86b5-4d83f9e424c5 (FEATURE-TestCoverage.md)
  intent: The application's complete pytest suite runs from the application root and every test in it passes.
  return code: 0
  stdout:
    ........................................................................ [ 64%]
    .......................................                                  [100%]
    111 passed in 1.18s
- GREEN (prepassed): 2055ee5d-fc95-573f-9177-3dcf6bd32a10 (FEATURE-TestCoverage.md)
  intent: At least one test selects and passes for adding a book.
  return code: 0
  stdout:
    ................................                                         [100%]
    32 passed, 79 deselected in 0.51s
- GREEN (prepassed): 0a4197e1-5651-5a58-9bb2-6e3fcd938599 (FEATURE-TestCoverage.md)
  intent: At least one test selects and passes for listing books in the order they were added.
  return code: 0
  stdout:
    .....................................                                    [100%]
    37 passed, 74 deselected in 0.78s
- GREEN (prepassed): d8fc831e-10f0-5fd4-9420-dc79c74c40d8 (FEATURE-TestCoverage.md)
  intent: At least one test selects and passes for removing a book.
  return code: 0
  stdout:
    .......................                                                  [100%]
    23 passed, 88 deselected in 0.96s
- GREEN (prepassed): f915daa9-4498-5ff7-b783-63549ad73668 (FEATURE-TestCoverage.md)
  intent: At least one test selects and passes for rejecting an empty title or author.
  return code: 0
  stdout:
    ........................                                                 [100%]
    24 passed, 87 deselected in 0.32s

## Post-build programmatic acceptance
- PASS: 4efca10a-0d03-51a6-86b5-4d83f9e424c5 (FEATURE-TestCoverage.md)
  intent: The application's complete pytest suite runs from the application root and every test in it passes.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    ........................................................................ [ 64%]
    .......................................                                  [100%]
    111 passed in 1.21s
- PASS: 2055ee5d-fc95-573f-9177-3dcf6bd32a10 (FEATURE-TestCoverage.md)
  intent: At least one test selects and passes for adding a book.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    ................................                                         [100%]
    32 passed, 79 deselected in 0.50s
- PASS: 0a4197e1-5651-5a58-9bb2-6e3fcd938599 (FEATURE-TestCoverage.md)
  intent: At least one test selects and passes for listing books in the order they were added.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    .....................................                                    [100%]
    37 passed, 74 deselected in 0.86s
- PASS: d8fc831e-10f0-5fd4-9420-dc79c74c40d8 (FEATURE-TestCoverage.md)
  intent: At least one test selects and passes for removing a book.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    .......................                                                  [100%]
    23 passed, 88 deselected in 0.55s
- PASS: f915daa9-4498-5ff7-b783-63549ad73668 (FEATURE-TestCoverage.md)
  intent: At least one test selects and passes for rejecting an empty title or author.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    ........................                                                 [100%]
    24 passed, 87 deselected in 0.33s

## Build summary
(no summary returned)
