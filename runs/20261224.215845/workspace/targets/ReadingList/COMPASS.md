# COMPASS: ReadingList

## Compass
A web application that keeps a reader's list of books to read. A reader adds a book with a title and author, views books in the order added, and removes a book. The product exists so a reader can track what they intend to read, with every behavior covered by automated tests.

## Constraints
- The completed application shall provide a POSIX-compatible `bin/test.sh` at the application root.
- `sh bin/test.sh` shall exit zero only when every automated test passes.
- The final build story runs `sh bin/test.sh` after every implementation story and preserves its command, exit code, standard output, and standard error.

## Guardrails
- Never reject a valid submission or accept an empty title or author.
- Never show a removed book on a subsequent read.
- Never present books in an order other than the order they were added.
- Never run a subset of the automated suite as the release gate.

<!-- drydock:build-write-guardrail:start -->
## Build Write Guardrail

- Authorized build directory: `/home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/ReadingList`
- Authorized Target directory: `/home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/workspace/targets/ReadingList`
- Build agents have permission to create, modify, and remove files required by the active build block inside these authorized directories.
- No path outside these authorized directories may be modified.
- Protected Drydock artifacts:
  - `/home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/workspace/targets/ReadingList/blueprint/`
  - `/home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/workspace/targets/ReadingList/MANIFEST.md`
  - `/home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/workspace/targets/ReadingList/COMPASS.md`
  - `/home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/workspace/targets/ReadingList/QuarterDeck/`
  - `/home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/workspace/targets/ReadingList/evidence/`
<!-- drydock:build-write-guardrail:end -->
