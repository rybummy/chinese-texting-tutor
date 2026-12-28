"""The database tables, written as Python classes.

After changing a class here, create a migration so the database changes too.
"""

from sqlalchemy import CheckConstraint, MetaData, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    # Predictable names, so a later migration can refer to a constraint.
    metadata = MetaData(
        naming_convention={
            "pk": "pk_%(table_name)s",
            "uq": "uq_%(table_name)s_%(column_0_N_name)s",
            "ck": "ck_%(table_name)s_%(constraint_name)s",
            "fk": "fk_%(table_name)s_%(column_0_N_name)s_%(referred_table_name)s",
            "ix": "ix_%(table_name)s_%(column_0_N_name)s",
        }
    )


class Word(Base):
    """A word we can teach. Nothing about any learner belongs here."""

    __tablename__ = "words"
    __table_args__ = (
        UniqueConstraint("language", "characters"),
        CheckConstraint("language IN ('cantonese', 'mandarin')", name="language"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    language: Mapped[str]
    characters: Mapped[str]
    yale: Mapped[str]
    meaning: Mapped[str]
