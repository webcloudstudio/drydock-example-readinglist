# Evidence: Block 9 · Feature (block-9)

- block type: block
- date: 2026-12-22
- resulting state: closed/verified
- story points (combined assembled cost): 3900
- execution id: -

## Stories built
- Provide the POSIX bin/test.sh runner that executes the complete automated test suite. (test-runner) [story]

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 816)
- implements: FEATURE-TestRunner.md (SP 850)
- context: ARCHITECTURE_compact.md (SP 388)
- context: DATABASE_compact.md (SP 251)

## Pre-build acceptance observation
- GREEN (prepassed): 2ce43df7-dfda-59ba-93e6-a0010138a0ea (FEATURE-TestRunner.md)
  intent: The runner script is valid POSIX sh syntax, so it runs under a POSIX shell.
  return code: 0
- GREEN (prepassed): 4a6ec23f-e557-52f5-b55e-48bc266a41b0 (FEATURE-TestRunner.md)
  intent: Running the complete suite through the scoring entry point exits zero only when every automated test passes.
  return code: 0
  stdout:
    ........................................................................ [ 64%]
    .......................................                                  [100%]
    111 passed in 1.16s

## Post-build programmatic acceptance
- PASS: 2ce43df7-dfda-59ba-93e6-a0010138a0ea (FEATURE-TestRunner.md)
  intent: The runner script is valid POSIX sh syntax, so it runs under a POSIX shell.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 4a6ec23f-e557-52f5-b55e-48bc266a41b0 (FEATURE-TestRunner.md)
  intent: Running the complete suite through the scoring entry point exits zero only when every automated test passes.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/.drydock-candidates/25a1510a-f9e9-4c9d-a4c3-c6485ff22809/4a92e930-a4fb-4fcd-805d-b40bba9af72d/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    ........................................................................ [ 64%]
    .......................................                                  [100%]
    111 passed in 1.36s

## Build summary
(no summary returned)
