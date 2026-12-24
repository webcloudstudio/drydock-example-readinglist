# MANIFEST: ReadingList
updated:     2026-12-24T22:01:12+00:00
state:       approved
blocks:      7

applied_specs: |
  ARCHITECTURE.md sha256=804bbb60b2cff74f1a6815f06029f27e9e71baf4189464086b85645e99c5ae11 commit=bda4e5688eca774334e779bf8903576c850065a5 applied_by=block-6 applied_at=2026-12-24T22:06:07+00:00 build_sha256=1471cd54c7598a2073d18905cf249b5e47c2bb1a37c19877f4a4db0ce9fbfa0d
  DATABASE.md sha256=74f281785245fdd333d10c93404328e818c9702c0e2ad348512509bd5217e05f commit=bda4e5688eca774334e779bf8903576c850065a5 applied_by=block-6 applied_at=2026-12-24T22:06:07+00:00 build_sha256=b2a8a6fb6c6ec0e0083b83a43b7a01233955d49af38a7fc97e9b63388f39ad85 database_operations=FEATURE-BOOKS-001:48360ac96fefcdbf95f71af1397f42ef337e0b0599e11fd3fe121fbacec43875;FEATURE-BOOKS-002:212e6adfa437e2299df2d15aad17f8649d17d7f8c0b77489aa2b772da416473a;FEATURE-BOOKS-003:91cca7afe9e3e24480ca8a2a2c0f7cc9eda5c32dffa236b6a4adf4709db6b987
  FEATURE-AutomatedTests.md sha256=014a5d2ade5599695672e68b09b302eb2d3ef0271c3bdd159a1971671d56f5b2 commit=bda4e5688eca774334e779bf8903576c850065a5 applied_by=block-6 applied_at=2026-12-24T22:06:07+00:00 build_sha256=4e0218ba77fd6b80e9779233816eee1bb725557b9ba5702ce13494fb215e2ff5
  FEATURE-BookEntry.md sha256=fbb4c874a69967a1f8e38ea01517990812c885262969d0affb17e1ffbf771133 commit=bda4e5688eca774334e779bf8903576c850065a5 applied_by=block-3 applied_at=2026-12-24T22:03:53+00:00 build_sha256=aab55666fd72788fdfda6420ed06bae388f44719da6664a355af895b95b91405
  FEATURE-BookList.md sha256=493fe015a8483f738cf8758edd41b3c54d3964e0b5b607dd79df3d3df6c06cf6 commit=bda4e5688eca774334e779bf8903576c850065a5 applied_by=block-4 applied_at=2026-12-24T22:05:06+00:00 build_sha256=90aac191052f3b71937a000e471e0a39ee5ea2b885c1d131289bd2a67bf337d2
  FEATURE-BookRemove.md sha256=b9663f61466f6f20c5a808f165552bdd928acb33530e1dcdad30a96bc2cc32b5 commit=bda4e5688eca774334e779bf8903576c850065a5 applied_by=block-5 applied_at=2026-12-24T22:06:03+00:00 build_sha256=94828b37cfebcc7bec4678a2ba55c1dff9b6a74290cc5cdd2bed667a8f14655f
  FEATURE-BookValidation.md sha256=c67dbf1bc7e7538f83b11bd428dd4548d252b39abecfda430c73e2f73a04207c commit=bda4e5688eca774334e779bf8903576c850065a5 applied_by=block-4 applied_at=2026-12-24T22:05:06+00:00 build_sha256=a9247b3af9af83751fab889ce3d56a8a695619a73edd0e344b75c07c7a0467e4
  VERIFICATION.md sha256=40d5680e58e969ceb6ae03c8642db6b811f7f14af66f15d77243ecc030451aaf commit=bda4e5688eca774334e779bf8903576c850065a5 applied_by=block-7 applied_at=2026-12-24T22:06:11+00:00 build_sha256=2a83b1652a179269709fc707e2aaad866b92065bc3afddf7500c684016667807
## story 1: Establish the project tree, Python environment, dependency manifest, Flask app factory, and bin/test.sh runner stub.
id: foundation
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-1.md
summary: Establish the project tree, Python environment, dependency manifest, Flask app factory, and bin/test.sh runner stub.
type: foundational
kind: capability
phase: 1
block: 1
implements: ARCHITECTURE.md
stack: common.md, python.md, flask.md
stack_mode: builder
size: 8733
provides: create_app
instructions: |
  Create the project root with `.venv` (via `uv venv`), `pyproject.toml`, and committed `uv.lock`.
  Add `app_server/__init__.py` exposing `create_app() -> Flask` and `app_server/testing.py` exposing `web_client()`.
  Add `bin/test.sh` as a POSIX `sh` script that runs `pytest -q` from the application root and exits with its status.
acceptance: yes
state: closed/implemented

## story 2: Provision the SQLite book store declared in DATABASE.md.
id:           database
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-2.md
summary:      Provision the SQLite book store declared in DATABASE.md.
type:         foundational
kind:         capability
phase:        1
block:        2
implements:   DATABASE.md
context:      ARCHITECTURE.md
instructions: |
  Declare the books table and its access patterns in DATABASE.md; the persistence package is generated from it.
  The store is SQLite at DATABASE_PATH, defaulting to data/app.db.
stack:        persistence.md, sqlite.md
stack_mode:   builder
size:         18009
provides:     books.create, books.list, books.delete
depends:      foundation
acceptance:   yes
state: closed/implemented

## story 3: Let a reader add a book with a title and author and see it in the list.
id: book-entry
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-3.md
summary: Let a reader add a book with a title and author and see it in the list.
type: feature
kind: capability
phase: 1
block: 3
implements: FEATURE-BookEntry.md
covers: BOOK-ENTRY-001
accepts: st-002
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: python.md, flask.md
stack_mode: consumer
size: 7854
provides: POST /books
consumes: books.create
instructions: Accept title and author in POST /books, store the book through books.create, and return the stored book.
acceptance: yes
depends: foundation, database
state: closed/implemented

## story 4: Reject a submission whose title or author is empty, reporting the reason.
id: book-reject-empty
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-4.md
summary: Reject a submission whose title or author is empty, reporting the reason.
type: service
kind: capability
phase: 1
block: 4
implements: FEATURE-BookValidation.md
covers: BOOK-ENTRY-002
accepts: st-005
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: python.md, flask.md
stack_mode: consumer
size: 8404
provides: validation of POST /books
consumes: POST /books
instructions: |
  Reject an empty or whitespace-only title or author with HTTP 400 and a JSON body containing an `error` field.
  Do not store a rejected submission.
acceptance: yes
depends: book-entry
state: closed/implemented

## story 5: Show the reading list in the order books were added.
id: book-list
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-4.md
summary: Show the reading list in the order books were added.
type: service
kind: capability
phase: 1
block: 4
implements: FEATURE-BookList.md
covers: BOOK-LIST-001
accepts: st-003
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: python.md, flask.md
stack_mode: consumer
size: 7995
provides: GET /books
consumes: books.list
instructions: Return books in insertion order through books.list, ordered by ascending id.
acceptance: yes
depends: book-entry
state: closed/implemented

## story 6: Let a reader remove a book so it is omitted from the next read.
id: book-remove
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-5.md
summary: Let a reader remove a book so it is omitted from the next read.
type: service
kind: capability
phase: 1
block: 5
implements: FEATURE-BookRemove.md
covers: BOOK-LIST-002
accepts: st-004
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: python.md, flask.md
stack_mode: consumer
size: 8023
provides: DELETE /books/{id}
consumes: books.delete, GET /books
instructions: Remove the book through books.delete, then return it absent from GET /books.
acceptance: yes
depends: book-list
state: closed/implemented

## story 7: Provide automated tests covering adding, listing, removing, and rejecting books.
id: automated-tests
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-6.md
summary: Provide automated tests covering adding, listing, removing, and rejecting books.
type: feature
kind: test harness
phase: 1
block: 6
implements: FEATURE-AutomatedTests.md
covers: TESTS-001
accepts: st-006
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: python.md, pytest
stack_mode: builder
size: 7756
provides: pytest suite
consumes: POST /books, GET /books, DELETE /books/{id}
instructions: Assemble the pytest suite covering each behavior. Each behavior story owns its own criteria.
acceptance: yes
depends: book-reject-empty, book-list, book-remove
state: closed/implemented

## story 8: Run the complete automated suite as the release gate through bin/test.sh.
id: terminal-gate
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-7.md
summary: Run the complete automated suite as the release gate through bin/test.sh.
type: feature
kind: test harness
phase: 1
block: 7
implements: VERIFICATION.md
covers: TESTS-002
accepts: st-001
stack: python.md
stack_mode: consumer
size: 3901
provides: bin/test.sh
consumes: pytest suite
instructions: Run the full suite via `sh bin/test.sh` with Suite: full. Exit status is the verdict.
acceptance: yes
depends: automated-tests
state: closed/implemented
