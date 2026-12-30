"""How the code connects to Postgres."""

import os

from sqlalchemy import Engine, create_engine

# Matches compose.yaml. In production, DATABASE_URL replaces it.
LOCAL_URL = "postgresql+psycopg://tutor:tutor@127.0.0.1:5432/tutor"


def database_url() -> str:
    return os.environ.get("DATABASE_URL", LOCAL_URL)


def make_engine() -> Engine:
    return create_engine(database_url())
