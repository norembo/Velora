# VELORA Token Saver v1

Token Saver adds an opt-in, reversible compact representation and reusable
content-addressed context. It does not alter the VAP wire format by default.

## Python

```python
from token_saver import encode_compact, decode_compact, ContextStore

payload = {"protocol": "VAP", "type": "message.send",
           "from": "agent.a", "body": {"text": "hello"}}
wire = encode_compact(payload)
restored = decode_compact(wire)
assert restored == payload

contexts = ContextStore()
reference = contexts.put({"policy": "shared context"})
same_context = contexts.get(reference["context_hash"])
```

Unknown fields are preserved. Encoding is deterministic and reversible.
A missing context must trigger a full-context fallback; never guess or silently
drop context. Persisted context stores must verify SHA-256 on retrieval.

## Security and compatibility

- Do not rewrite a signed VAP envelope after signing.
- Keep the original canonical signed bytes for signature verification.
- Compact application payloads only where both peers negotiate support.
- Legacy JSON VAP remains the default fallback.
- Context references are hints, not authorization. Apply normal VAP identity,
  signature, nonce, replay and access-control checks.
- Do not put secrets in shared contexts.

## Measure honestly

The optional `token_count()` helper uses `tiktoken` with
`cl100k_base` when installed. Without it, the result is `None`.
Compare token counts for the exact same semantic payload in standard JSON and
compact JSON. Report transport compression separately: zlib reduces bytes,
not necessarily LLM tokens. Include tokenizer name/version, payload corpus,
mean/median and round-trip correctness in benchmark reports.

## Current scope

This increment provides the codec, SHA-256 context cache interface, delta and batching helpers, plus explicit peer capability negotiation and a size-based compact/JSON fallback. It remains opt-in and does not modify the VAP Bus or WebSocket transport automatically. Distributed context storage and production token benchmarks are not implemented.

## Delta and batching

`create_delta(previous, current)` produces a top-level set/delete patch tied
to the SHA-256 hash of the exact base object. `apply_delta` refuses a mismatched
base; the caller must request the full state instead. This intentionally avoids
guessing when peers are out of sync. `batch_messages` groups ordered message
objects into bounded batches without dropping or reordering them.

These helpers are building blocks only: distributed cache synchronization, retention, authorization and wiring negotiation into a live network transport remain deployment work.

## Peer negotiation and safe fallback

`negotiate_encoding(local_capabilities, peer_capabilities)` selects compact
encoding only when both peers advertise `velora-compact-v1`; otherwise it
returns `json`. `encode_for_peer(payload, peer_capabilities)` additionally
checks whether compact JSON is at least the configured number of bytes smaller
(default 8) before selecting it. The returned `encoding` label must travel as
transport metadata. The receiver uses `decode_from_transport(encoding, data)`.

These functions accept unsigned application payloads only. Do not pass a
signed VAP envelope through the codec: signatures cover the canonical original
message. Legacy peers continue receiving ordinary JSON.

## Reproducible benchmark

Install the optional tokenizer and run:

```bash
python -m pip install -r requirements-token-saver.txt
python benchmarks/token_saver.py
```

The script compares the exact same sample payloads with `cl100k_base`.
It reports bytes and token counts separately. Results depend on the tokenizer
and corpus; do not extrapolate two samples into a production savings claim.

## Transport adapter (Python)

`TokenSaverTransport` provides a per-peer, transport-agnostic adapter.
Unknown peers default to JSON. Call `set_peer_capabilities(peer_id, caps)`
only after the peer's capabilities have been authenticated. Then call
`pack(peer_id, unsigned_application_payload)` and send both returned fields
(`encoding` and `data`) as transport metadata. The receiver calls
`TokenSaverTransport.unpack(packet)`.

This adapter does not modify the VAP Bus or WebSocket implementation, and it
must not be given a signed envelope. A network transport still needs to carry
the encoding label and authenticate capability negotiation.
