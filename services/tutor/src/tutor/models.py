"""The database tables, written as Python classes.

After changing a class here, create a migration so the database changes too.
"""

from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    MetaData,
    UniqueConstraint,
    func,
)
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


class Learner(Base):
    """A learner who is learning words."""

    __tablename__ = "learners"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    phone_number: Mapped[str]
    background: Mapped[str]


class Exercise(Base):
    """An exercise for a learner to complete."""

    __tablename__ = "exercises"

    id: Mapped[int] = mapped_column(primary_key=True)
    learner_id: Mapped[int] = mapped_column(ForeignKey("learners.id"))
    word_id: Mapped[int] = mapped_column(ForeignKey("words.id"))
    content: Mapped[str]
    sent_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )


class Submission(Base):
    """A submission for an exercise."""

    __tablename__ = "submissions"

    id: Mapped[int] = mapped_column(primary_key=True)
    learner_id: Mapped[int] = mapped_column(ForeignKey("learners.id"))
    exercise_id: Mapped[int] = mapped_column(ForeignKey("exercises.id"))
    content: Mapped[str]
    sent_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    correct: Mapped[bool]
