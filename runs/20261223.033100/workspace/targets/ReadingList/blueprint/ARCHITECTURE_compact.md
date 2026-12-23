<!-- Compacted from ARCHITECTURE.md sha256=a718efefe53ef2d07e0bae752f5c81b68e6a28a9e19e406b197bfdd8d2012858 on 2026-12-22 by drydock build agent -->

- Flask app: `app_server/__init__.py` `create_app() -> Flask`; `app_server/testing.py` `web_client() -> werkzeug Client`. Startup calls `require_environment(("flask","werkzeug"))` before third-party imports; never installs deps.
- Modules: `app_server/validation.py` (validation; stdlib only) · `app_server/books.py` (`books_bp`: `POST /books`, `GET /books`, `DELETE /books/<id>`; uses validation + `persistence` only) · `app_server/pages.py` (`GET /`; service calls only).
- Persistence: only generated `persistence/` reaches store. Caller uses `db.books.create|list|delete`. DSN: `DATABASE_URL`, else `DATABASE_PATH`, else `data/app.db`.
- Books listed in insertion order (ascending id); no route reorders.
- Empty title/author rejection lives in `validation.py` and the add-book route, not persistence.
- No config keys, file stores, or external services.
