<!-- Compacted from DATABASE.md sha256=fdf071d8e95df1711453969fd5a01e657697486c8a7d773e4b1d2656545d9d05 on 2026-12-22 by drydock build agent -->

Table `books`: id INTEGER PK (insertion-ordered), title TEXT NOT NULL, author TEXT NOT NULL.
Operations (`db.books.<op>`): `create(title=str, author=str) -> BookRecord(id,title,author)`; `list() -> list[BookRecord]` ordered by id asc; `delete(id=int) -> BooksDeleteOutput(id)`.
Generated package `persistence/`: `open_database(dsn) -> Database`, `initialize_database(dsn)` (explicit init only), `persistence.testing.db_session()` (rollback) and `committed_session()`. SQLite default; PostgreSQL via DSN.
