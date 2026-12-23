# Evidence: Block 4 · Service (block-4)

- block type: block
- date: 2026-12-22
- resulting state: closed/verified
- story points (combined assembled cost): 6379
- execution id: -

## Stories built
- A reader views books in the order they were added. (book-list) [story]
- An empty title or author is rejected with a reason naming the empty field. (book-reject-empty) [story]

## Acceptance tooling authorization
- FEATURE-BookList.md#f3f2c4e9-3c23-5736-a061-1a74948834ad: python-package=flask; scope=test; authorization=existing Target environment
- FEATURE-BookList.md#2feb4a65-d2c6-508e-b5c8-669b6a9de365: python-package=flask; scope=test; authorization=existing Target environment
- FEATURE-BookValidation.md#d379012a-f889-5f2e-b40a-4791367439a4: python-package=flask; scope=test; authorization=existing Target environment
- FEATURE-BookValidation.md#c4ed8c0a-3653-5ac9-87a4-7af1c78bfbd7: python-package=flask; scope=test; authorization=existing Target environment
- FEATURE-BookValidation.md#3d65eb22-16f7-5da2-b144-6bebab9b006e: python-package=flask; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 871)
- implements: FEATURE-BookList.md (SP 1080)
- context: ARCHITECTURE_compact.md (SP 435)
- context: DATABASE_compact.md (SP 250)
- stack: flask_compact.md (SP 773)
- implements: FEATURE-BookValidation.md (SP 1399)

## Pre-build acceptance observation
- GREEN (prepassed): f3f2c4e9-3c23-5736-a061-1a74948834ad (FEATURE-BookList.md)
  intent: Two books added in sequence appear in the list in the order they were added.
  return code: 0
  stdout:
    303
    303
    200
- GREEN (prepassed): 2feb4a65-d2c6-508e-b5c8-669b6a9de365 (FEATURE-BookList.md)
  intent: The store returns books created in sequence with ascending identifiers, matching insertion order.
  return code: 0
- GREEN (prepassed): d379012a-f889-5f2e-b40a-4791367439a4 (FEATURE-BookValidation.md)
  intent: A submission with an empty title is rejected with status 400, its message names the title, and nothing is stored.
  return code: 0
  stdout:
    400
    title is required
- GREEN (prepassed): c4ed8c0a-3653-5ac9-87a4-7af1c78bfbd7 (FEATURE-BookValidation.md)
  intent: A submission with an empty author is rejected with status 400, its message names the author, and nothing is stored.
  return code: 0
  stdout:
    400
    author is required
- GREEN (prepassed): 3d65eb22-16f7-5da2-b144-6bebab9b006e (FEATURE-BookValidation.md)
  intent: A submission whose title is only whitespace is rejected with status 400 and nothing is stored.
  return code: 0
  stdout:
    400

## Post-build programmatic acceptance
- PASS: f3f2c4e9-3c23-5736-a061-1a74948834ad (FEATURE-BookList.md)
  intent: Two books added in sequence appear in the list in the order they were added.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    303
    303
    200
- PASS: 2feb4a65-d2c6-508e-b5c8-669b6a9de365 (FEATURE-BookList.md)
  intent: The store returns books created in sequence with ascending identifiers, matching insertion order.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: d379012a-f889-5f2e-b40a-4791367439a4 (FEATURE-BookValidation.md)
  intent: A submission with an empty title is rejected with status 400, its message names the title, and nothing is stored.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    400
    title is required
- PASS: c4ed8c0a-3653-5ac9-87a4-7af1c78bfbd7 (FEATURE-BookValidation.md)
  intent: A submission with an empty author is rejected with status 400, its message names the author, and nothing is stored.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    400
    author is required
- PASS: 3d65eb22-16f7-5da2-b144-6bebab9b006e (FEATURE-BookValidation.md)
  intent: A submission whose title is only whitespace is rejected with status 400 and nothing is stored.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/.drydock-candidates/fada65b9-f9f3-46e4-adc9-49331f156087/b70bade8-0c88-4925-9415-0a2e247c5234/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    400

## Build summary
(no summary returned)
