# Blueprint Analysis: ReadingList

## Commander Expectations

- assert the application lets a reader add a book with a title and an author
- assert the application shows books in the order they were added
- assert the application lets a reader remove a book
- assert an empty title or author is rejected with a clear error message
- assert every supplied automated test for each behavior is present and runs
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
| BOOK-LIST-001 | View the reading list in the order books were added | Given a list with several books, the list shows them in insertion order |
| BOOK-LIST-002 | Remove a book from the reading list | Removing a book omits it from the list on the next read |

### Feature: Book Entry

| ID | Story | High-level AC |
|---|---|---|
| BOOK-ENTRY-001 | Add a book with a title and author | Submitting a title and author stores the book and shows it in the list |
| BOOK-ENTRY-002 | Reject a submission with an empty title or author | An empty title or author is rejected and the reason is reported |

### Feature: Automated Tests

| ID | Story | High-level AC |
|---|---|---|
| TESTS-001 | Provide tests covering adding, listing, removing, and rejecting books | Automated tests exist for each behavior listed in the sources |
| TESTS-002 | Provide POSIX-compatible `bin/test.sh` runner | `sh bin/test.sh` runs the complete suite from the application root |

## Story Guidance

Named stories planning must produce. Authoritative record: `STORY_GUIDANCE.json`.

None.

## Surfaced Acceptance Criteria

| ID | Story ID | Criterion |
|---|---|---|
| AC-001 | BOOK-ENTRY-001 | The application shall store the submitted title and author and show the new book in the list. |
| AC-002 | BOOK-ENTRY-002 | The application shall report the reason when a submission is rejected for an empty title or empty author. |
| AC-003 | BOOK-LIST-001 | The application shall present books in the order they were added. |
| AC-004 | BOOK-LIST-002 | The application shall omit a removed book from the list on the next read. |
| AC-005 | TESTS-002 | The application shall provide `bin/test.sh` at the application root, runnable with `sh`, that exits zero only when every automated test passes. |

## Source Inventory

| Path | Content kind | Disposition | Reason |
|---|---|---|---|
| `sources/full_test.sh` | code | analyzed | readable UTF-8 |
| `sources/reading-list.md` | markdown | analyzed | readable UTF-8 |

## Relationship Model

| Source or group | Relationship type | Related source or group | Evidence | Delivery implication |
|---|---|---|---|---|
| sources/reading-list.md | dependency | sources/full_test.sh | Source states `sh bin/test.sh` is the completion gate; full_test.sh dispatches to it | Terminal verification story depends on every implementation story |
| sources/full_test.sh | dispatcher-to-deliverable | bin/test.sh (application-produced) | full_test.sh execs `sh bin/test.sh` and fails when absent | Build must produce bin/test.sh before the proof gate runs |
| Book Entry features | implementation-to-test | Automated Tests feature | Source: "includes automated tests for each behavior" | Each behavior story carries its own test coverage |

## Source Roles

| Path | Role | Plan disposition | Build disposition |
|---|---|---|---|
| sources/reading-list.md | author intent | compass | prompt-only |
| sources/full_test.sh | conformance harness | context | stage |

## Planning Instructions

### Delivery Shape

Inferred system: a web application that persists a reader's list of books (title and author), with add, ordered list view, and remove operations, plus validation of empty fields. Inputs are reader submissions; outputs are the rendered list and rejection messages. Required flow: build the application and its automated tests, provide `bin/test.sh`, then run the complete suite as the release gate.

### Story Realization Map

- BOOK-ENTRY-001: sources/reading-list.md ("add a book with a title and author"). Capability story; requires persistence of book records.
- BOOK-ENTRY-002: sources/reading-list.md ("empty title or author is rejected with a clear error message"). Negative-path behavior.
- BOOK-LIST-001: sources/reading-list.md ("view the books in the order added"). Requires stable ordering in persistence.
- BOOK-LIST-002: sources/reading-list.md ("remove a book"). Requires removal persisted and reflected on next read.
- TESTS-001: sources/reading-list.md ("includes automated tests for each behavior"). Test harness story.
- TESTS-002: sources/reading-list.md and sources/full_test.sh ("provides a POSIX-compatible bin/test.sh"). Terminal proof gate; depends on all implementation stories and declares `Suite: full`.

### Test and Acceptance Strategy

Focused story tests run per story and are scoped (`Suite: scoped`). The terminal verification story (TESTS-002) runs `sh sources/full_test.sh` unfiltered and gates on its exit status. Sea Trials carry the project-wide proof.

### Sequencing and Dependencies

Implementation stories (BOOK-ENTRY-001, BOOK-ENTRY-002, BOOK-LIST-001, BOOK-LIST-002) precede TESTS-001. TESTS-001 precedes TESTS-002. Ordering within the Book Entry feature: add before reject-validation verification.

### Source Conflicts and Gaps

None. Stack not declared in sources; conventional web stack proposed in TECHNOLOGY_STACK.md. Persistence model not stated; in-application persistence proposed as conventional default, recorded in TECHNOLOGY_STACK.md notes.

## Analysis Notes
generated: 2026-12-24
blueprint: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/workspace/targets/ReadingList/blueprint

Quality: Ready
  blockers: 0
  questions: 0
  features: 3
  stories: 6
  stack: not declared
  display_name: not proposed
  short_description: not proposed

None.
