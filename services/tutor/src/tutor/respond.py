"""Decides what to say back. Plain functions: no web server, no network."""

from tutor.messages import InboundMessage, OutboundMessage


def respond(message: InboundMessage) -> list[OutboundMessage]:
    """Return the replies to one message.

    It returns a list because a later reply may be several texts, or none.
    """
    return [
        OutboundMessage(
            conversation_id=message.conversation_id,
            channel=message.channel,
            text=f"You said: {message.text}",
        )
    ]
