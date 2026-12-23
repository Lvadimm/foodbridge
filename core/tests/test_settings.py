import os

import dj_database_url
import pytest
from django.conf import settings


@pytest.mark.skipif("DATABASE_URL" in os.environ, reason="a database is configured")
def test_sqlite_is_the_default_database():
    assert settings.DATABASES["default"]["ENGINE"] == "django.db.backends.sqlite3"


def test_postgres_url_is_understood():
    # Same call settings.py makes, with the kind of URL we'd use for Postgres.
    config = dj_database_url.parse("postgres://fb:secret@localhost:5432/foodbridge")

    assert config["ENGINE"] == "django.db.backends.postgresql"
    assert config["NAME"] == "foodbridge"
    assert config["HOST"] == "localhost"
