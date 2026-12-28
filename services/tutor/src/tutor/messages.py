"""The message format shared by the gateway and the tutor.

Nothing here mentions Photon. The gateway translates each vendor's payload
into these models, so changing vendor does not touch the tutor.
"""

from typing import Annotated, Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, StringConstraints

Channel = Literal["imessage", "telegram"]
NonBlank = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class InboundMessage(BaseModel):
    """A text the learner sent us."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    message_id: NonBlank  # The vendor's ID. Step 3 uses it to skip duplicates.
    conversation_id: NonBlank  # Where a reply should go.
    channel: Channel
    text: NonBlank
    sent_at: AwareDatetime  # Must include a time zone.


class OutboundMessage(BaseModel):
    """A text we want the gateway to send."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    conversation_id: NonBlank
    channel: Channel
    text: NonBlank
