"""Copy words from a CSV into the database.

Safe to run again: a word that is already there is updated, not duplicated.
"""

import csv
import sys
from pathlib import Path

from sqlalchemy import Connection
from sqlalchemy.dialects.postgresql import insert

from tutor.db import make_engine
from tutor.models import Word

COLUMNS = ["language", "characters", "yale", "meaning"]


def read_words(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file, strict=True)
        if reader.fieldnames != COLUMNS:
            raise ValueError(f"{path} must have the columns {', '.join(COLUMNS)}")
        rows = list(reader)

    for number, row in enumerate(rows, start=1):
        # A missing value is None; extra values land under the key None.
        if None in row or not all(value and value.strip() for value in row.values()):
            raise ValueError(
                f"{path}, word {number}: needs exactly {len(COLUMNS)} values"
            )
    return rows


def save_words(connection: Connection, rows: list[dict[str, str]]) -> None:
    statement = insert(Word)
    statement = statement.on_conflict_do_update(
        index_elements=[Word.language, Word.characters],
        set_={
            "yale": statement.excluded.yale,
            "meaning": statement.excluded.meaning,
        },
    )
    connection.execute(statement, rows)


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("Usage: python -m tutor.load_words data/words.csv")
    rows = read_words(Path(sys.argv[1]))
    # begin() saves everything at the end, or nothing if any row fails.
    with make_engine().begin() as connection:
        save_words(connection, rows)
    print(f"Loaded {len(rows)} words")


if __name__ == "__main__":
    main()
