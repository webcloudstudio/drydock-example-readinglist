# MANIFEST: ReadingList
updated:     2026-12-23T04:35:51+00:00
state:       approved
blocks:      7

applied_specs: |
  ARCHITECTURE.md sha256=24d8ce76e142e7031210624707d746192318cf2650aeaea375253a8adadbe4a4 commit=3a4dd2bc9b61243631af3b6e6ff1f2c0f1ba9976 applied_by=block-3 applied_at=2026-12-23T04:38:40+00:00 build_sha256=fcf23d473842f9b11a0ecf59062cccdf35569af34cb82ad61c12ef4e8924ae14
  ARCHITECTURE_compact.md sha256=4c29556aaf6d42f4bb462b4fd95b4cd4fe7139de349f690e47fc9a60157bfb7a commit=e982917f3a54e734a567f8258438571bcd976e7f applied_by=block-7 applied_at=2026-12-23T04:40:39+00:00 build_sha256=4c29556aaf6d42f4bb462b4fd95b4cd4fe7139de349f690e47fc9a60157bfb7a
  DATABASE.md sha256=fdf071d8e95df1711453969fd5a01e657697486c8a7d773e4b1d2656545d9d05 commit=3a4dd2bc9b61243631af3b6e6ff1f2c0f1ba9976 applied_by=block-3 applied_at=2026-12-23T04:38:40+00:00 build_sha256=779dc8f0d1b0a6f6326b8412dc435bd38ceaf718eaa99d81d03ef0ec29bddd21 database_operations=FEATURE-BOOK-001:5c3041986ed01a1cc6544d6766543050dca4db5bb031c4b517be4f3df7dd4323;FEATURE-BOOK-002:d7d1c0f242725d80b3b31d6f1ed35bc2612f96005ddc29ef29ace3ee75e45815;FEATURE-BOOK-003:91cca7afe9e3e24480ca8a2a2c0f7cc9eda5c32dffa236b6a4adf4709db6b987
  DATABASE_compact.md sha256=67d46e94f7f3bd7f102031db8505ad8978200edb803b7af0905519b7e801d6eb commit=e982917f3a54e734a567f8258438571bcd976e7f applied_by=block-7 applied_at=2026-12-23T04:40:39+00:00 build_sha256=67d46e94f7f3bd7f102031db8505ad8978200edb803b7af0905519b7e801d6eb
  FEATURE-AutomatedTests.md sha256=fdef4a01b83554ab282fb2306d0ee974958c4975f88eba87b1bc0aa9a0180435 commit=3a4dd2bc9b61243631af3b6e6ff1f2c0f1ba9976 applied_by=block-6 applied_at=2026-12-23T04:40:31+00:00 build_sha256=eadb0348161bc52518d287d919bd6854e5df17b4183fb0079ca52ac81646b70a
  FEATURE-BookAdd.md sha256=437ae3946d9d6abd70b90b2f61e4c5309e137cb9e4a31919064cdd1a9f426daa commit=3a4dd2bc9b61243631af3b6e6ff1f2c0f1ba9976 applied_by=block-3 applied_at=2026-12-23T04:38:40+00:00 build_sha256=9b21b04b9818282de4efd5c7ab7552ac653457cdca8aba9a263935ae227e66f4
  FEATURE-BookList.md sha256=9174501cf671f96ea269349cc87c60899824f7c714360d026208901144ae32c1 commit=3a4dd2bc9b61243631af3b6e6ff1f2c0f1ba9976 applied_by=block-4 applied_at=2026-12-23T04:38:46+00:00 build_sha256=0a40d6c95d67c6d823579a32a16ab41ee907f0887c97744d1f315c409049496b
  FEATURE-BookRemove.md sha256=2156aa84cf132bf63695f2a7a06d6280779ab99b5dc91f5d2f71e0ef6599be21 commit=3a4dd2bc9b61243631af3b6e6ff1f2c0f1ba9976 applied_by=block-5 applied_at=2026-12-23T04:39:55+00:00 build_sha256=66ad7cd25946cb7fca15c0c2392249fe0d8041220961fd863606df6cf59d2167
  FEATURE-BookValidation.md sha256=3693cb9ade43a5f49dc6d22c30ac669bed14c4306017eab36ee1b08591e87956 commit=3a4dd2bc9b61243631af3b6e6ff1f2c0f1ba9976 applied_by=block-4 applied_at=2026-12-23T04:38:46+00:00 build_sha256=c51141ebaca6dcac2702c75b670e3b2acf39143f988da7abf6a74d2671650fc0
  FEATURE-TestRunner.md sha256=d8fdb19cb0210055017642c146cf4deb17f570b2d8ef7e92ec36c906a3b00c26 commit=3a4dd2bc9b61243631af3b6e6ff1f2c0f1ba9976 applied_by=block-7 applied_at=2026-12-23T04:40:39+00:00 build_sha256=ac69de2c43779cd753c268eb18366f2c5227dd00f78e05026f5760cacddda714
## story 1: Establish the Flask application factory, project layout, and the bin/test.sh runner.
id: foundation
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-1.md
summary: Establish the Flask application factory, project layout, and the bin/test.sh runner.
type: foundational
kind: capability
phase: 1
block: 1
implements: ARCHITECTURE.md
stack: python.md, flask.md
stack_mode: builder
size: 6455
provides: create_app
instructions: |
  Create the application package with create_app() -> Flask, a pyproject.toml, and a uv-managed .venv
  with a committed uv.lock. Provide bin/test.sh as a POSIX sh runner that runs the full pytest suite
  from the application root and exits with pytest's exit status. Do not install dependencies at startup.
acceptance: yes
state: closed/implemented

## story 2: Provide the SQLite persistence layer for the reading list.
id:           database
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-2.md
summary:      Provide the SQLite persistence layer for the reading list.
type:         foundational
kind:         capability
phase:        1
block:        2
implements:   DATABASE.md
context:      ARCHITECTURE.md
instructions: |
  Declare a books table with id as the primary key, title, author, and an insertion-ordered sequence.
  Expose create, list (ordered by id ascending), and delete by id through the generated persistence package.
stack:        persistence.md, sqlite.md, python.md
stack_mode:   builder
size:         18422
provides:     books.create, books.list, books.delete
depends:      foundation
acceptance:   yes
state: closed/implemented

## story 3: A reader adds a book with a title and an author.
id: book-add
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-3.md
summary: A reader adds a book with a title and an author.
type: service
kind: capability
phase: 1
block: 3
implements: FEATURE-BookAdd.md
covers: BOOK-001
accepts: st-002
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: flask.md, python.md
stack_mode: consumer
size: 8229
provides: POST /books
consumes: books.create
instructions: Accept title and author from a form submission on POST /books, store the book, and show it in the list.
acceptance: yes
depends: foundation, database
state: closed/implemented

## story 4: A reader views books in the order they were added.
id: book-list
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-4.md
summary: A reader views books in the order they were added.
type: service
kind: capability
phase: 1
block: 4
implements: FEATURE-BookList.md
covers: BOOK-002
accepts: st-003
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: flask.md, python.md
stack_mode: consumer
size: 8243
provides: GET /books
consumes: books.list
instructions: Render GET /books with every stored book in insertion order.
acceptance: yes
depends: foundation, database, book-add
state: closed/implemented

## story 5: An empty title or author is rejected with a reason naming the empty field.
id: book-reject-empty
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-4.md
summary: An empty title or author is rejected with a reason naming the empty field.
type: service
kind: capability
phase: 1
block: 4
implements: FEATURE-BookValidation.md
covers: BOOK-004
accepts: st-005
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: flask.md, python.md
stack_mode: consumer
size: 8597
provides: POST /books validation
consumes: books.create
instructions: |
  Reject a submission whose title or author is empty or whitespace-only. Respond with HTTP 400 and a
  message naming the empty field, and store nothing.
acceptance: yes
depends: book-add
state: closed/implemented

## story 6: A reader removes a book so it no longer appears in the list.
id: book-remove
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-5.md
summary: A reader removes a book so it no longer appears in the list.
type: service
kind: capability
phase: 1
block: 5
implements: FEATURE-BookRemove.md
covers: BOOK-003
accepts: st-004
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: flask.md, python.md
stack_mode: consumer
size: 8804
provides: DELETE /books/{id}
consumes: books.delete
instructions: Remove the book identified by id on DELETE /books/{id}. A later GET /books omits it.
acceptance: yes
depends: foundation, database, book-list
state: closed/implemented

## story 7: Provide automated tests covering add, ordered list, remove, and empty-field rejection.
id: automated-tests
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-6.md
summary: Provide automated tests covering add, ordered list, remove, and empty-field rejection.
type: service
kind: test harness
phase: 1
block: 6
implements: FEATURE-AutomatedTests.md
covers: TEST-001
accepts: st-006
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: python.md
stack_mode: consumer
size: 8352
consumes: POST /books, GET /books, DELETE /books/{id}
instructions: Write pytest tests for each behavior using the web_client fixture. Each behavior has at least one test.
acceptance: yes
depends: book-add, book-list, book-reject-empty, book-remove
state: closed/implemented

## story 8: Terminal verification: the full suite passes through bin/test.sh.
id: test-runner
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-7.md
summary: Terminal verification: the full suite passes through bin/test.sh.
type: feature
kind: test harness
phase: 1
block: 7
implements: FEATURE-TestRunner.md
covers: TEST-002
accepts: st-001
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: python.md
stack_mode: consumer
size: 8039
instructions: |
  Terminal story. Its acceptance declares Suite: full and runs sh sources/full_test.sh from the application root.
  It requires exit status zero and that every automated test passes.
acceptance: yes
depends: foundation, database, book-add, book-list, book-reject-empty, book-remove, automated-tests
state: closed/implemented
