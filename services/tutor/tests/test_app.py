import pytest
from fastapi.testclient import TestClient

from tutor.app import app

client = TestClient(app)

VALID = {
    "message_id": "m1",
    "conversation_id": "c1",
    "channel": "imessage",
    "text": "你好",
    "sent_at": "2026-12-28T19:10:00Z",
}


def test_health() -> None:
    assert client.get("/health").json() == {"status": "ok"}


def test_message_gets_an_echo() -> None:
    response = client.post("/messages", json=VALID)

    assert response.status_code == 200
    assert response.json() == [
        {"conversation_id": "c1", "channel": "imessage", "text": "You said: 你好"}
    ]


@pytest.mark.parametrize(
    "change",
    [
        {"text": "   "},
        {"message_id": ""},
        {"channel": "fax"},
        {"sent_at": "2026-12-28T19:10:00"},  # no time zone
        {"surprise": "field"},
    ],
)
def test_bad_messages_are_rejected(change: dict[str, str]) -> None:
    response = client.post("/messages", json=VALID | change)

    assert response.status_code == 422
