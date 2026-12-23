# COMPASS: ReadingList

## Compass
A web application for a reader who keeps a list of books to read. It lets the reader add a book by title and author, view books in the order added, and remove a book. Its automated tests are part of the deliverable, and it must provide a POSIX-compatible test runner.

## Constraints
- The application provides `bin/test.sh` at the application root, runnable with `sh bin/test.sh`.
- `sh bin/test.sh` exits zero only when every automated test passes.
- The final build story runs `sh bin/test.sh` after every implementation story and preserves command, exit code, standard output, and standard error.

## Guardrails
- Never accept an empty title or an empty author; reject with a clear error message.
- Never present books in an order other than the order they were added.
- Never report a test run as passing unless every automated test passes.
- Never filter, skip, or reinterpret the complete test suite when verifying delivery.

<!-- drydock:build-write-guardrail:start -->
## Build Write Guardrail

- Authorized build directory: `/home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/build/ReadingList`
- Authorized Target directory: `/home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/workspace/targets/ReadingList`
- Build agents have permission to create, modify, and remove files required by the active build block inside these authorized directories.
- No path outside these authorized directories may be modified.
- Protected Drydock artifacts:
  - `/home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/workspace/targets/ReadingList/blueprint/`
  - `/home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/workspace/targets/ReadingList/MANIFEST.md`
  - `/home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/workspace/targets/ReadingList/COMPASS.md`
  - `/home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/workspace/targets/ReadingList/QuarterDeck/`
  - `/home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/workspace/targets/ReadingList/evidence/`
<!-- drydock:build-write-guardrail:end -->
