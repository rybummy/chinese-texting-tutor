"""Gives each test a clean database, separate from the one you use."""

from collections.abc import Iterator
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from sqlalchemy import Connection, Engine, create_engine, make_url, text

from tutor.db import database_url

SERVICE = Path(__file__).parent.parent


@pytest.fixture(scope="session")
def engine() -> Iterator[Engine]:
    url = make_url(database_url())
    test_url = url.set(database="tutor_test")
    # CREATE DATABASE cannot run inside a transaction, hence AUTOCOMMIT.
    admin = create_engine(url, isolation_level="AUTOCOMMIT")
    with admin.connect() as connection:
        connection.execute(text("DROP DATABASE IF EXISTS tutor_test WITH (FORCE)"))
        connection.execute(text("CREATE DATABASE tutor_test"))
    admin.dispose()

    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("DATABASE_URL", test_url.render_as_string(hide_password=False))
        command.upgrade(Config(SERVICE / "alembic.ini"), "head")
        # Fails if models.py changed and no migration was written for it.
        command.check(Config(SERVICE / "alembic.ini"))

    test_engine = create_engine(test_url)
    yield test_engine
    test_engine.dispose()


@pytest.fixture
def connection(engine: Engine) -> Iterator[Connection]:
    with engine.connect() as connection:
        yield connection
        connection.rollback()  # Undo whatever the test wrote.
