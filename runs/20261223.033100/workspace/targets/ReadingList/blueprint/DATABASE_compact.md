<!-- Compacted from DATABASE.md sha256=5cdabf88e8b2fcd77bc18c303f083021af739c1b610822d066e40fde12466e35 on 2026-12-22 by drydock build agent -->

- `books` table: `id INTEGER PK autoincrement` (insertion order), `title TEXT NOT NULL`, `author TEXT NOT NULL`.
- `books.create(title: str, author: str) -> BookRow` (write; stores values exactly as given).
- `books.list() -> list[BookRow]` (read; no filters; order `id` asc).
- `books.delete(id: int) -> BookDeleteOutput{id}` (write; match by id; returns None when nothing matched).
- `BookRow{id:int, title:str, author:str}`.
- Persistence does not validate empty fields; that belongs to the calling story.
