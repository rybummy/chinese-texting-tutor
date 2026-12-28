"""Alembic runs this file for every command. It connects and applies migrations."""

from alembic import context

from tutor.db import make_engine
from tutor.models import Base

with make_engine().connect() as connection:
    # target_metadata lets --autogenerate compare our classes with the database.
    context.configure(connection=connection, target_metadata=Base.metadata)
    with context.begin_transaction():
        context.run_migrations()
