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

This first increment provides the codec, SHA-256 context cache interface and
transport compression helper. It does not yet implement distributed context
storage, automatic delta generation, batching, or production token benchmarks.

## Delta and batching

`create_delta(previous, current)` produces a top-level set/delete patch tied
to the SHA-256 hash of the exact base object. `apply_delta` refuses a mismatched
base; the caller must request the full state instead. This intentionally avoids
guessing when peers are out of sync. `batch_messages` groups ordered message
objects into bounded batches without dropping or reordering them.

These helpers are building blocks only: distributed cache synchronization,
retention, authorization and network-level negotiation remain deployment work.

## Reproducible benchmark

Install the optional tokenizer and run:

```bash
python -m pip install -r requirements-token-saver.txt
python benchmarks/token_saver.py
```

The script compares the exact same sample payloads with `cl100k_base`.
It reports bytes and token counts separately. Results depend on the tokenizer
and corpus; do not extrapolate two samples into a production savings claim.
