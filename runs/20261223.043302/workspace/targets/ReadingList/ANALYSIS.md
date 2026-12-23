# Blueprint Analysis: ReadingList

## Commander Expectations

- assert the application provides a web-based interface for keeping a list of books to read
- assert a reader can add a book with a title and an author
- assert a reader can view books in the order they were added
- assert a reader can remove a book
- assert an empty title or empty author is rejected with a clear error message
- assert the application includes automated tests for each behavior
- assert the application provides a POSIX-compatible `bin/test.sh` that runs the complete automated test suite from the application root
- assert `sh bin/test.sh` exits zero only when every test passes

## Crew

| Crew | Charge |
|---|---|
| Commander | Defines intent and decides what done means. |
| Team Lead | Confirms epic completeness and stakeholder expectations. |
| Planning Crew | Authors atomic specifications and the ordered Manifest. |
| Shipyard Crew | Builds the tickets without synchronous Commander access. |

## Story List

### Feature: Book List Management

| ID | Story | High-level AC |
|---|---|---|
| BOOK-001 | Add a book with title and author | When a reader submits a title and an author, the book is stored and shown in the list |
| BOOK-002 | View books in the order added | Books are presented in the order they were added |
| BOOK-003 | Remove a book from the list | When a reader removes a book, it is omitted from the list on the next read |
| BOOK-004 | Reject empty title or author on add | If a submission has an empty title or empty author, the application rejects it and reports the reason |

### Feature: Test Coverage and Delivery Gate

| ID | Story | High-level AC |
|---|---|---|
| TEST-001 | Provide automated tests for each behavior | Automated tests exist for adding, listing in order, removing, and rejecting empty fields |
| TEST-002 | Provide POSIX-compatible `bin/test.sh` runner | `sh bin/test.sh` runs the complete automated suite from the application root and exits zero only when every test passes |

## Story Guidance

Named stories planning must produce. Authoritative record: `STORY_GUIDANCE.json`.

None.

## Surfaced Acceptance Criteria

| ID | Story ID | Criterion |
|---|---|---|
| AC-001 | BOOK-001 | A submitted book appears in the list after submission |
| AC-002 | BOOK-004 | The rejection message identifies which field (title or author) was empty |
| AC-003 | TEST-002 | The runner's standard output, standard error, and exit code are preserved as build evidence |

## Source Inventory

| Path | Content kind | Disposition | Reason |
|---|---|---|---|
| `sources/full_test.sh` | code | analyzed | readable UTF-8 |
| `sources/reading-list.md` | markdown | analyzed | readable UTF-8 |

## Relationship Model

| Source or group | Relationship type | Related source or group | Evidence | Delivery implication |
|---|---|---|---|---|
| sources/full_test.sh | dependency | bin/test.sh | `full_test.sh` dispatches to `bin/test.sh` from the application root (`sources/full_test.sh`) | Application must deliver `bin/test.sh` before the scoring harness can pass |
| sources/reading-list.md | test-kit-to-implementation | BOOK-001..BOOK-004, TEST-001 | `sources/reading-list.md`: "The application includes automated tests for each behavior" | Each behavior story ships with tests |
| sources/reading-list.md | instruction-to-test | TEST-002 | `sources/reading-list.md`: "`sh bin/test.sh` exits zero only when every test passes" | Terminal verification gates on the full suite |

## Source Roles

| Path | Role | Plan disposition | Build disposition |
|---|---|---|---|
| sources/reading-list.md | normative specification and conformance test suite | compass | prompt-only |
| sources/full_test.sh | conformance harness | context | stage |

## Planning Instructions

### Delivery Shape

System: a web application with a list of books to read. Inputs: reader-submitted title and author, reader-issued removals. Outputs: the rendered ordered book list and rejection messages for invalid submissions. Required flow: add → list → remove, with validation on add. Delivery includes `bin/test.sh` at the application root.

### Story Realization Map

- BOOK-001: `sources/reading-list.md` (add with title and author). Requires a persistence capability and a web submission route.
- BOOK-002: `sources/reading-list.md` (order added). Depends on BOOK-001 for ordering data.
- BOOK-003: `sources/reading-list.md` (remove). Depends on BOOK-001.
- BOOK-004: `sources/reading-list.md` (empty title or author rejected). Depends on BOOK-001.
- TEST-001: `sources/reading-list.md` (automated tests per behavior). Depends on BOOK-001 through BOOK-004.
- TEST-002: `sources/reading-list.md`, `sources/full_test.sh` (`bin/test.sh` runner). Terminal verification story; depends on every implementation story and TEST-001.

### Test and Acceptance Strategy

Focused story tests cover each behavior in its own story. TEST-002 is the single terminal verification story. Its acceptance assertion declares `Suite: full` and runs `sh sources/full_test.sh` from the application root. Every other story stays bounded and runs only its own slice (`Suite: scoped`).

### Sequencing and Dependencies

BOOK-001 precedes BOOK-002, BOOK-003, and BOOK-004. TEST-001 follows the behavior stories. TEST-002 follows all implementation and test stories.

### Source Conflicts and Gaps

None. The sources do not define a conflicting definition of any shared concept. Storage technology, persistence durability, and the web stack are not named; these are recorded as proposed defaults in `TECHNOLOGY_STACK.md` and are not raised as questions.

## Analysis Notes
generated: 2026-12-22
blueprint: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.043302/workspace/targets/ReadingList/blueprint

Quality: Ready
  blockers: 0
  questions: 0
  features: 2
  stories: 6
  stack: not declared
  display_name: not proposed
  short_description: not proposed

Selected behaviors (narrowest consistent with sources): books are stored in insertion order; removal is by identifier and takes effect on the next list read; rejection names the empty field. Persistence durability beyond the running application is not stated and is not assumed.
