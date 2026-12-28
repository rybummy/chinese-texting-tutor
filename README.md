# Chinese texting tutor

A vocabulary tutor that lives in iMessage. Cantonese first; Mandarin will be a separate course.

## How it fits together

```
iMessage <-> Photon <-> gateway (TypeScript) -> queue -> tutor (Python)
                              ^                            |
                              +---------- replies ---------+
```

| Part | Status |
| --- | --- |
| Tutor service, `services/tutor` | Echoes messages |
| Gateway | Not built yet |
| Queue | Not built yet |
| Scheduled nudge | Not built yet |
| AWS deploy | Not built yet |

## Run it

Install [uv](https://docs.astral.sh/uv/), then:

```sh
cd services/tutor
uv run uvicorn tutor.app:app --reload
```

Open http://localhost:8000/docs to send it a message from your browser.

Checks, the same ones CI runs:

```sh
uv run ruff format --check . && uv run ruff check . && uv run mypy src tests && uv run pytest
```

What was built and why, one step at a time, is in [`docs/steps`](docs/steps).
