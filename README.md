# Chinese texting tutor

A vocabulary tutor that lives in iMessage. Cantonese first; Mandarin will be a separate course.

## Set up the database

Install [Docker Desktop](https://docs.docker.com/desktop/setup/install/mac-install/) and [uv](https://docs.astral.sh/uv/getting-started/installation/), and open Docker Desktop. Then:

```sh
docker compose up -d --wait                          # start Postgres
cd services/tutor
uv run alembic upgrade head                          # create the tables
uv run python -m tutor.load_words data/words.csv     # load the starter words
```

Look inside:

```sh
docker compose exec db psql -U tutor -c "SELECT * FROM words LIMIT 5"
```

## Everyday commands

| To | Run |
| --- | --- |
| Stop Postgres and keep the data | `docker compose down` |
| Stop Postgres and **delete** the data | `docker compose down -v` |
| Create a migration after editing `models.py` | `uv run alembic revision --autogenerate -m "what changed"` |
| Apply new migrations | `uv run alembic upgrade head` |
| Run the checks CI runs | `uv run ruff format --check . && uv run ruff check . && uv run mypy src tests && uv run pytest` |

Run the `uv` commands from `services/tutor`. Read a new migration before applying it, because Alembic can miss things: it sees a renamed column as one deleted and one added.
