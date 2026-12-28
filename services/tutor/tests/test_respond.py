from datetime import UTC, datetime

from tutor.messages import InboundMessage
from tutor.respond import respond


def test_echoes_text_to_the_same_conversation() -> None:
    message = InboundMessage(
        message_id="m1",
        conversation_id="c1",
        channel="imessage",
        text="你好",
        sent_at=datetime(2026, 12, 28, tzinfo=UTC),
    )

    [reply] = respond(message)

    assert reply.text == "You said: 你好"
    assert reply.conversation_id == "c1"
    assert reply.channel == "imessage"
