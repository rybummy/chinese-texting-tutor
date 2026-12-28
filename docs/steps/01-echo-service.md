# Step 1: a service that echoes

**Goal:** the smallest version of the tutor that can be run, tested and changed safely. It has no phone, queue or cloud yet.

## Read the code in this order

1. `src/tutor/messages.py` defines what a message looks like.
2. `src/tutor/respond.py` decides what to say back.
3. `src/tutor/app.py` makes that available over HTTP.
4. `tests/` checks both layers.
5. `.github/workflows/ci.yml` runs the checks on every pull request.

## Ideas worth being able to explain

### Validate at the boundary

`InboundMessage` is a Pydantic model. FastAPI checks every request against it and answers 422 if the request is wrong, so `respond()` never sees a blank text or a time without a time zone. Code past the boundary can trust its input.

`extra="forbid"` rejects unknown fields. The cost is that adding a field means deploying the tutor before the gateway. The benefit is that a mismatch between the two fails loudly.

### Keep decisions apart from delivery

`respond()` is a plain function: a message goes in and replies come out. It knows nothing about HTTP. In step 3 messages will arrive from a queue instead, and `respond()` will not have to change.

### Keep the vendor at the edge

No file here mentions Photon. The gateway will translate Photon's format into ours. If we switch to Telegram, the tutor stays as it is.

### Locked dependencies

`pyproject.toml` says which versions are acceptable. `uv.lock` records the exact ones in use. CI installs with `--locked`, so it fails if the two disagree and otherwise tests the same versions you run.

## Try it

1. Start the service (see the README) and open http://localhost:8000/docs.
2. Send a valid message to `POST /messages`.
3. Remove the `Z` from `sent_at` and send it again. Read the 422 error.
4. In `respond.py`, reply with `message.text` reversed. Run `uv run pytest` and see which tests fail, then undo it.

## Check yourself

- Why does `respond()` return a list rather than one message?
- Photon may deliver the same message twice. What happens today if it does, and which field will let us fix that?
