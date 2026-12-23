<!-- Compacted from ARCHITECTURE.md sha256=24d8ce76e142e7031210624707d746192318cf2650aeaea375253a8adadbe4a4 on 2026-12-22 by drydock build agent -->

Flask app `app_server`: `create_app() -> Flask` (settings from `load_settings()`, stores DSN in `app.config["DATABASE_DSN"]`, registers `books` blueprint; does not open or create schema). `app_server.testing.web_client()` -> Flask test client with TESTING on.
Settings (`app_server/config.py`): `DATABASE_URL` else `DATABASE_PATH` else `data/app.db`. Only this module reads them.
Routes: GET /books -> 200 HTML list in insertion order; POST /books (form `title`, `author`) -> 303 to /books, or 400 when a field is empty or whitespace-only (nothing stored); DELETE /books/{id} -> 204, or 404 when unknown (not yet implemented).
Layering: route -> service (`app_server/services.py`, no Flask) -> `db.books.<op>(...)`. Per-request store open via `persistence.open_database(dsn)`; never share connections across request threads.
Guardrails: routes hold no persistence code; app code never imports the SQL driver; no automatic dependency install; `bin/test.sh` exits with pytest's status.
