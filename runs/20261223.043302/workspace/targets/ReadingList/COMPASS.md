# COMPASS: ReadingList

## Compass
A small web application that lets a reader keep a list of books to read. The reader adds a book with a title and author, views books in the order added, and removes books. The product exists so a reader can track reading intentions simply, with every behavior covered by automated tests and a POSIX shell runner that gates delivery.

## Constraints
- The application must provide a POSIX-compatible `bin/test.sh` at the application root.
- `sh bin/test.sh` runs the complete automated test suite from the application root.
- The build story runs `bin/test.sh` after every implementation story and preserves command, exit code, stdout, and stderr as evidence.
- Books are presented strictly in the order they were added.

## Guardrails
- Never accept an empty title or empty author; reject the submission and report the reason.
- Never report `bin/test.sh` as passing unless every automated test passes (exit zero).
- Never filter, skip, or reinterpret the supplied scoring harness `sources/full_test.sh`.
- Never omit a book from the list except through an explicit removal.

<!-- drydock:build-write-guardrail:start -->
## Build Write Guardrail

- Authorized build directory: `/home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/build/ReadingList`
- Authorized Target directory: `/home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/workspace/targets/ReadingList`
- Build agents have permission to create, modify, and remove files required by the active build block inside these authorized directories.
- No path outside these authorized directories may be modified.
- Protected Drydock artifacts:
  - `/home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/workspace/targets/ReadingList/blueprint/`
  - `/home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/workspace/targets/ReadingList/MANIFEST.md`
  - `/home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/workspace/targets/ReadingList/COMPASS.md`
  - `/home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/workspace/targets/ReadingList/QuarterDeck/`
  - `/home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/workspace/targets/ReadingList/evidence/`
<!-- drydock:build-write-guardrail:end -->
