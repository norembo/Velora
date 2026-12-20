#!/usr/bin/env python3
"""Compare standard and compact JSON token counts using the same tokenizer."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sdk" / "python"))
from token_saver import canonical_json, encode_compact, token_count

SAMPLES = [
    {"protocol":"VAP","type":"message.send","message_id":"m-001","from":"agent.writer","to":"agent.reviewer","timestamp":"2026-12-20T12:00:00Z","nonce":"n-001","body":{"description":"Review the deployment plan and identify security risks.","priority":"high"}},
    {"protocol":"VAP","type":"task.publish","message_id":"m-002","from":"agent.coordinator","to":"agent.worker","timestamp":"2026-12-20T12:01:00Z","nonce":"n-002","body":{"task_id":"task-42","created_by":"agent.coordinator","capabilities":["python","testing"],"description":"Run unit tests and report failures."}},
]


def main():
    rows = []
    for index, sample in enumerate(SAMPLES, 1):
        standard = canonical_json(sample).decode("utf-8")
        compact = encode_compact(sample).decode("utf-8")
        standard_tokens = token_count(standard)
        compact_tokens = token_count(compact)
        rows.append({
            "sample": index,
            "standard_utf8_bytes": len(standard.encode("utf-8")),
            "compact_utf8_bytes": len(compact.encode("utf-8")),
            "standard_tokens": standard_tokens,
            "compact_tokens": compact_tokens,
            "token_savings_percent": (
                round((standard_tokens - compact_tokens) / standard_tokens * 100, 2)
                if standard_tokens and compact_tokens is not None else None
            ),
        })
    print(json.dumps({
        "tokenizer": "tiktoken cl100k_base" if rows and rows[0]["standard_tokens"] is not None else None,
        "note": "No token percentages are reported when tiktoken is unavailable.",
        "samples": rows,
    }, indent=2))


if __name__ == "__main__":
    main()
