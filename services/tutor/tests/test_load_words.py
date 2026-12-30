from pathlib import Path

import pytest
from sqlalchemy import Connection, insert, select
from sqlalchemy.exc import IntegrityError

from tutor.load_words import read_words, save_words
from tutor.models import Word

STARTER_WORDS = Path(__file__).parent.parent / "data" / "words.csv"
BILL = {
    "language": "cantonese",
    "characters": "埋單",
    "yale": "màaih dāan",
    "meaning": "to get the bill",
}


def test_starter_words_have_no_duplicates() -> None:
    rows = read_words(STARTER_WORDS)

    assert len({(row["language"], row["characters"]) for row in rows}) == len(rows)


def test_loading_again_updates_instead_of_duplicating(connection: Connection) -> None:
    save_words(connection, [BILL])
    save_words(connection, [BILL | {"meaning": "to pay the bill"}])

    saved = connection.execute(select(Word.characters, Word.meaning)).all()
    assert [tuple(row) for row in saved] == [("埋單", "to pay the bill")]


def test_database_rejects_an_unknown_language(connection: Connection) -> None:
    with pytest.raises(IntegrityError):
        connection.execute(insert(Word).values(BILL | {"language": "cantonse"}))


@pytest.mark.parametrize(
    "text",
    [
        "characters,meaning\n埋單,to get the bill\n",  # wrong columns
        "language,characters,yale,meaning\ncantonese,埋單,,to pay\n",  # empty value
        "language,characters,yale,meaning\ncantonese,埋單,x,bus, train\n",  # no quotes
    ],
)
def test_bad_files_are_rejected(tmp_path: Path, text: str) -> None:
    path = tmp_path / "words.csv"
    path.write_text(text, encoding="utf-8")

    with pytest.raises(ValueError):
        read_words(path)
