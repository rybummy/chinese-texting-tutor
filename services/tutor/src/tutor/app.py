"""The HTTP layer. It checks input, calls respond(), and returns the result."""

from fastapi import FastAPI

from tutor.messages import InboundMessage, OutboundMessage
from tutor.respond import respond

app = FastAPI(title="Cantonese tutor")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/messages")
def receive_message(message: InboundMessage) -> list[OutboundMessage]:
    return respond(message)
