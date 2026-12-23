"""Behavior of the typed settings boundary: store location resolution."""

from app_server.config import DEFAULT_DATABASE_PATH, load_settings


def test_database_url_wins_over_database_path():
    settings = load_settings({"DATABASE_URL": "sqlite:///x.db", "DATABASE_PATH": "y.db"})
    assert settings.database_dsn == "sqlite:///x.db"


def test_database_path_used_when_url_absent():
    settings = load_settings({"DATABASE_PATH": "y.db"})
    assert settings.database_dsn == "y.db"


def test_default_store_is_data_app_db_when_nothing_is_set():
    assert load_settings({}).database_dsn == "data/app.db"
    assert DEFAULT_DATABASE_PATH == "data/app.db"


def test_blank_database_url_falls_through_to_database_path():
    settings = load_settings({"DATABASE_URL": "   ", "DATABASE_PATH": "y.db"})
    assert settings.database_dsn == "y.db"


def test_blank_values_fall_through_to_default():
    settings = load_settings({"DATABASE_URL": "", "DATABASE_PATH": " "})
    assert settings.database_dsn == "data/app.db"
