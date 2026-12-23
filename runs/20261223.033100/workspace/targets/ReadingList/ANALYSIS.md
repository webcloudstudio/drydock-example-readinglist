# Blueprint Analysis: ReadingList

## Commander Expectations

- assert the reader can add a book with a title and an author
- assert the reader can view books in the order they were added
- assert the reader can remove a book
- assert an empty title or author is rejected with a clear error message
- assert the application includes automated tests covering each behavior
- assert the completed application provides a POSIX-compatible `bin/test.sh` that exits zero only when every test passes

## Crew

| Crew | Charge |
|---|---|
| Commander | Defines intent and decides what done means. |
| Team Lead | Confirms epic completeness and stakeholder expectations. |
| Planning Crew | Authors atomic specifications and the ordered Manifest. |
| Shipyard Crew | Builds the tickets without synchronous Commander access. |

## Story List

### Feature: Book List

| ID | Story | High-level AC |
|---|---|---|
| BOOK-LIST-001 | Add a book to the reading list | Given a title and author, the book is stored and appears in the list |
| BOOK-LIST-002 | View books in the order added | The list displays books in insertion order |
| BOOK-LIST-003 | Remove a book from the reading list | A removed book is omitted from the list on the next read |

### Feature: Input Validation

| ID | Story | High-level AC |
|---|---|---|
| VALIDATION-001 | Reject a submission with an empty title or author | An empty title or author is rejected and the reason is reported |

### Feature: Test Coverage

| ID | Story | High-level AC |
|---|---|---|
| TEST-001 | Provide automated tests for each behavior | Automated tests exist for adding, listing in order, removing, and rejecting empty fields |
| TEST-002 | Provide POSIX-compatible `bin/test.sh` runner | `sh bin/test.sh` runs the complete suite and exits zero only when every test passes |

## Story Guidance

Named stories planning must produce. Authoritative record: `STORY_GUIDANCE.json`.

None.

## Surfaced Acceptance Criteria

| ID | Story ID | Criterion |
|---|---|---|
| AC-001 | BOOK-LIST-001 | When a reader submits a title and an author, the application stores the book and shows it in the list |
| AC-002 | BOOK-LIST-002 | The application presents books in the order they were added |
| AC-003 | BOOK-LIST-003 | When a reader removes a book, the application omits it from the list on the next read |
| AC-004 | VALIDATION-001 | If a submission carries an empty title or an empty author, then the application rejects it and reports the reason with a clear error message |
| AC-005 | TEST-001 | The application carries automated tests for adding, listing in order, removing, and rejecting empty title or author |
| AC-006 | TEST-002 | `sh bin/test.sh` runs from the application root and exits zero only when every automated test passes |

## Source Inventory

| Path | Content kind | Disposition | Reason |
|---|---|---|---|
| `sources/full_test.sh` | code | analyzed | readable UTF-8 |
| `sources/reading-list.md` | markdown | analyzed | readable UTF-8 |

## Relationship Model

| Source or group | Relationship type | Related source or group | Evidence | Delivery implication |
|---|---|---|---|---|
| `sources/reading-list.md` | instruction-to-test | `sources/full_test.sh` | Source requires `bin/test.sh` as a product deliverable; `full_test.sh` dispatches to it | Build `bin/test.sh` before the terminal verification story |
| `sources/full_test.sh` | dependency | `bin/test.sh` (application root) | `exec sh bin/test.sh` after existence check | Terminal verification gates on full suite run |
| Book List feature | dependency | Input Validation feature | Add operation must reject empty fields before storing | Validation logic precedes add behavior |
| Test Coverage feature | dependency | All behavior features | Tests cover add, list, remove, and rejection | Tests build after behavior stories |

## Source Roles

| Path | Role | Plan disposition | Build disposition |
|---|---|---|---|
| sources/reading-list.md | author intent | compass | prompt-only |
| sources/full_test.sh | conformance harness | context | stage |

## Planning Instructions

### Delivery Shape

The system is a web application that maintains a reading list. Inputs are reader-submitted title and author values. Outputs are the displayed ordered list of books. Execution flow: add, list, remove, with validation applied before storage. The product's automated test suite is run by `sh bin/test.sh` from the application root.

### Story Realization Map

| Story ID | Durable scope | Evidence | Related files | Requires |
|---|---|---|---|---|
| BOOK-LIST-001 | Add book operation and list display | sources/reading-list.md | Application persistence and web route | capability |
| BOOK-LIST-002 | Ordered listing | sources/reading-list.md | Application persistence and list route | capability |
| BOOK-LIST-003 | Remove book operation | sources/reading-list.md | Application persistence and remove route | capability |
| VALIDATION-001 | Empty field rejection with reason | sources/reading-list.md | Add route and validation | capability |
| TEST-001 | Automated tests per behavior | sources/reading-list.md | Test files under application | test harness |
| TEST-002 | POSIX `bin/test.sh` runner | sources/reading-list.md, sources/full_test.sh | `bin/test.sh` at application root | test harness, acceptance contract |

### Test and Acceptance Strategy

Focused story tests cover each behavior story in isolation. The terminal verification story (TEST-002) runs the complete suite through `sh sources/full_test.sh` with `Suite: full`, and gates on every implementation story. Non-terminal stories run only their own slice with `Suite: scoped`.

### Sequencing and Dependencies

Add and validation precede list and remove. Tests follow their behaviors. `bin/test.sh` is built alongside the test suite and is verified last.

### Source Conflicts and Gaps

None. The sources are internally consistent. Storage technology, web framework, and persistence are unspecified; these are recorded as conventional proposals in TECHNOLOGY_STACK.md rather than blockers.

## Analysis Notes
generated: 2026-12-22
blueprint: /home/barlo/projects/drydock/uat/ReadingList/runs/20261223.033100/workspace/targets/ReadingList/blueprint

Quality: Ready
  blockers: 0
  questions: 0
  features: 3
  stories: 6
  stack: not declared
  display_name: not proposed
  short_description: not proposed

None.
