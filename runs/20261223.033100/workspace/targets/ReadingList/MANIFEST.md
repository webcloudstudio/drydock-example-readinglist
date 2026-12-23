# MANIFEST: ReadingList
updated:     2026-12-23T03:34:02+00:00
state:       approved
blocks:      9

applied_specs: |
  ARCHITECTURE.md sha256=a718efefe53ef2d07e0bae752f5c81b68e6a28a9e19e406b197bfdd8d2012858 commit=c543b92890cd27e23368a1d70f05012548eb52ca applied_by=block-3 applied_at=2026-12-23T03:35:42+00:00 build_sha256=29f57366fd0877442f03c3bbc3a4a4e416440dad1894ece572da180602dac7e7
  ARCHITECTURE_compact.md sha256=3dbed1629082edb280d7ab725b652e3a15791fb8550d9852950fb3b493e531c2 commit=0b406b3ee613b93630bffbe742b56c3caecbdab0 applied_by=block-9 applied_at=2026-12-23T03:40:19+00:00 build_sha256=3dbed1629082edb280d7ab725b652e3a15791fb8550d9852950fb3b493e531c2
  DATABASE.md sha256=5cdabf88e8b2fcd77bc18c303f083021af739c1b610822d066e40fde12466e35 commit=c543b92890cd27e23368a1d70f05012548eb52ca applied_by=block-3 applied_at=2026-12-23T03:35:42+00:00 build_sha256=ddefb8e7a9f0a2539662236c54aeaf417d8946a88c39a0380204b8799376f529 database_operations=FEATURE-BOOK-001:48360ac96fefcdbf95f71af1397f42ef337e0b0599e11fd3fe121fbacec43875;FEATURE-BOOK-002:212e6adfa437e2299df2d15aad17f8649d17d7f8c0b77489aa2b772da416473a;FEATURE-BOOK-003:d913ada620540b013a0b99142cf402cee90f3e6454594424b6500bf8e0c68545
  DATABASE_compact.md sha256=6cdb30a708025a5f51155d26cf71a5790a0bd6c4c743368e68a6801462f1a63a commit=0b406b3ee613b93630bffbe742b56c3caecbdab0 applied_by=block-9 applied_at=2026-12-23T03:40:19+00:00 build_sha256=6cdb30a708025a5f51155d26cf71a5790a0bd6c4c743368e68a6801462f1a63a
  FEATURE-AddBook.md sha256=c5fc0f9c7011efd12d710b4cda26341c6e20dadfd93af416e60c8061fe9c3548 commit=c543b92890cd27e23368a1d70f05012548eb52ca applied_by=block-4 applied_at=2026-12-23T03:36:39+00:00 build_sha256=fc2ade8d9035e5c088400a610c41a2b7f2cf5610583aab10e4a8b4542f6a456f
  FEATURE-BookValidation.md sha256=5d01750fa9ac1d6c5b70a96856b56fc91b5dcab0dca530a8d392cb621e284eb4 commit=c543b92890cd27e23368a1d70f05012548eb52ca applied_by=block-3 applied_at=2026-12-23T03:35:42+00:00 build_sha256=2091da560cdfc7b5843a9214e82a3cb5ac0d2c06b70bf697530e3ed9760fa517
  FEATURE-ListBooks.md sha256=3cdcd54efc9f612bbf85b286daa6c76c32cbe0f1674197106a257af6d3fb5356 commit=c543b92890cd27e23368a1d70f05012548eb52ca applied_by=block-5 applied_at=2026-12-23T03:37:24+00:00 build_sha256=2df0f3a9d476928c6f827624e043f169aef2f44caa42f7cb3361ce179114b61f
  FEATURE-RemoveBook.md sha256=2b85ad4e9005183d202563f3d150644a6a5bd22111cc5c5ce6fc06bced3164b4 commit=c543b92890cd27e23368a1d70f05012548eb52ca applied_by=block-6 applied_at=2026-12-23T03:38:15+00:00 build_sha256=e9478ecbba8488c9383967527776e217e9d64c97f07d38bc1e23c64616eef006
  FEATURE-TestCoverage.md sha256=811140373291692476927ed7ae8d5681a10004565c89e1556f5d9edc62cde501 commit=c543b92890cd27e23368a1d70f05012548eb52ca applied_by=block-8 applied_at=2026-12-23T03:40:13+00:00 build_sha256=12e42a61d5affaa90dc18c349eaf98a067a9a75c176b806b8a68e35f285b002a
  FEATURE-TestRunner.md sha256=657af9431db38ded281c95006547e317a54b075dfef48a91850b4ea643b494e6 commit=c543b92890cd27e23368a1d70f05012548eb52ca applied_by=block-9 applied_at=2026-12-23T03:40:19+00:00 build_sha256=97c7a061cc9b4446f4c4af14549019b03e5934c68bd944310691e7bd032c672e
  SCREEN-ReadingList.md sha256=f8f2f70fa0317f0d895fe77242e8da9e08d01f393c25bac3405566ba35f826f8 commit=c543b92890cd27e23368a1d70f05012548eb52ca applied_by=block-7 applied_at=2026-12-23T03:39:49+00:00 build_sha256=4b6a659ecdcd2bf169e8716e03c0e9df1f048cc86a0713d407c89b36f15e68d6
## story 1: Establish the Python project tree, uv environment, pytest runner, and Flask application factory.
id:           foundation
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-1.md
summary:      Establish the Python project tree, uv environment, pytest runner, and Flask application factory.
type:         foundational
kind:         capability
phase:        1
block:        1
implements:   ARCHITECTURE.md
instructions: |
  Create pyproject.toml and the committed uv.lock, with the .venv created by uv venv.
  Add the app_server package with create_app() returning a Flask application.
  Add app_server/testing.py with web_client() returning the Flask test client.
  Add the startup environment check before third-party imports.
  Do not add routes or persistence here.
stack:        python.md, flask.md
stack_mode:   builder
size:         5086
provides:     create_app
acceptance:   yes
state: closed/implemented

## story 2: Provide the declared persistence contract for books, using the SQLite engine.
id:           database
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-2.md
summary:      Provide the declared persistence contract for books, using the SQLite engine.
type:         foundational
kind:         capability
phase:        1
block:        2
implements:   DATABASE.md
instructions: |
  Generate the persistence package from DATABASE.md and apply schema.sql to the configured store.
  The DATABASE step writes no application persistence code.
  Declare the books table with an integer primary key, a title, and an author.
stack:        persistence.md, sqlite.md, python.md
stack_mode:   builder
size:         16164
provides:     books.create, books.list, books.delete
depends:      foundation
acceptance:   yes
state: closed/implemented

## story 3: Reject a book submission whose title or author is empty.
id: book-validation
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-3.md
summary: Reject a book submission whose title or author is empty.
type: service
kind: capability
phase: 1
block: 3
implements: FEATURE-BookValidation.md
covers: VALIDATION-001
accepts: st-005
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: python.md
stack_mode: consumer
size: 7202
provides: validate_book
instructions: |
  Provide validate_book(title, author) that returns the accepted title and author with surrounding whitespace removed.
  An empty or whitespace-only title or author raises a validation error whose message names the empty field.
acceptance: yes
depends: foundation
state: closed/implemented

## story 4: Add a book with a title and author to the reading list.
id: add-book
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-4.md
summary: Add a book with a title and author to the reading list.
type: service
kind: capability
phase: 1
block: 4
implements: FEATURE-AddBook.md
covers: BOOK-LIST-001
accepts: st-002
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: python.md, flask.md
stack_mode: consumer
size: 8658
provides: POST /books
consumes: validate_book, books.create
instructions: |
  Accept a JSON body with title and author. Validate them with validate_book before storing.
  Store the book through books.create and return 201 with the stored book.
  A validation failure returns 400 with a JSON error message naming the empty field.
acceptance: yes
depends: foundation, database, book-validation
state: closed/implemented

## story 5: List the books in the order they were added.
id: list-books
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-5.md
summary: List the books in the order they were added.
type: service
kind: capability
phase: 1
block: 5
implements: FEATURE-ListBooks.md
covers: BOOK-LIST-002
accepts: st-003
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: python.md, flask.md
stack_mode: consumer
size: 7679
provides: GET /books
consumes: books.list
instructions: |
  Return all books ordered by ascending id, which is insertion order, as a JSON list.
  Return an empty list when no books exist.
acceptance: yes
depends: foundation, database, add-book
state: closed/implemented

## story 6: Remove a book from the reading list.
id: remove-book
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-6.md
summary: Remove a book from the reading list.
type: service
kind: capability
phase: 1
block: 6
implements: FEATURE-RemoveBook.md
covers: BOOK-LIST-003
accepts: st-004
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: python.md, flask.md
stack_mode: consumer
size: 7649
provides: DELETE /books/{id}
consumes: books.delete
instructions: |
  Delete the book with the given id through books.delete.
  Return 204 when the book is removed. Return 404 when no book has that id.
  A removed book is absent from GET /books on the next read.
acceptance: yes
depends: foundation, database, add-book, list-books
state: closed/implemented

## story 7: Provide the browser page for adding, viewing, and removing books.
id: reading-list-screen
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-7.md
summary: Provide the browser page for adding, viewing, and removing books.
type: service
kind: capability
phase: 1
block: 7
implements: SCREEN-ReadingList.md
accepts: st-002, st-003, st-004, st-005
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: python.md, flask.md
stack_mode: consumer
size: 8053
provides: GET /
consumes: POST /books, GET /books, DELETE /books/{id}
instructions: |
  Serve an HTML page at GET / with a form for title and author, the ordered book list, and a remove control per book.
  The page calls the book routes and shows validation errors returned by POST /books.
  Styling is plain CSS embedded in the page.
acceptance: yes
depends: foundation, add-book, list-books, remove-book
state: closed/implemented

## story 8: Provide automated tests covering adding, listing in order, removing, and rejecting empty fields.
id: test-coverage
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-8.md
summary: Provide automated tests covering adding, listing in order, removing, and rejecting empty fields.
type: feature
kind: test harness
phase: 1
block: 8
implements: FEATURE-TestCoverage.md
covers: TEST-001
accepts: st-006
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: python.md
stack_mode: consumer
size: 7287
instructions: |
  Assemble the pytest suite covering each behavior story.
  Each behavior has at least one test that exercises its route or function through the application.
  The suite runs with pytest -q from the application root.
acceptance: yes
depends: add-book, list-books, remove-book, book-validation, reading-list-screen
state: closed/implemented

## story 9: Provide the POSIX bin/test.sh runner that executes the complete automated test suite.
id: test-runner
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-9.md
summary: Provide the POSIX bin/test.sh runner that executes the complete automated test suite.
type: feature
kind: test harness
phase: 1
block: 9
implements: FEATURE-TestRunner.md
covers: TEST-002
accepts: st-001
context: ARCHITECTURE_compact.md, DATABASE_compact.md
stack: python.md
stack_mode: consumer
size: 6769
instructions: |
  Create bin/test.sh at the application root as a POSIX sh script.
  It selects the .venv/bin/python interpreter and runs pytest -q, exiting with that exit status.
  This is the terminal story. Its acceptance runs the complete suite through sources/full_test.sh with Suite: full.
acceptance: yes
depends: foundation, database, book-validation, add-book, list-books, remove-book, reading-list-screen, test-coverage
state: closed/implemented
