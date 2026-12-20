import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sdk" / "python"))
from token_saver import (
    ContextStore, decode_compact, decode_transport, encode_compact,
    encode_transport, content_hash, create_delta, apply_delta, batch_messages,
)


class TokenSaverTests(unittest.TestCase):
    def test_round_trip_known_and_unknown_fields(self):
        value = {"protocol": "VAP", "type": "task.publish", "from": "agent.a",
                 "body": {"description": "hello", "custom_field": [1, True, None]}}
        self.assertEqual(decode_compact(encode_compact(value)), value)

    def test_round_trip_short_alias_and_escape_keys(self):
        value = {"protocol": "VAP", "p": "literal-short-key",
                 "~custom": "literal-tilde-key",
                 "body": {"t": "literal-type-alias", "custom": 1}}
        self.assertEqual(decode_compact(encode_compact(value)), value)

    def test_deterministic_encoding(self):
        a = {"to": "b", "from": "a", "type": "message.send"}
        b = {"type": "message.send", "from": "a", "to": "b"}
        self.assertEqual(encode_compact(a), encode_compact(b))

    def test_context_reference_and_integrity(self):
        store = ContextStore()
        value = {"system": "shared", "rules": ["one", "two"]}
        ref = store.put(value)
        self.assertEqual(store.get(ref["context_hash"]), value)
        self.assertEqual(len(ref["context_id"]), 24)
        self.assertEqual(content_hash(value), ref["context_hash"])

    def test_missing_context_requires_full_context_fallback(self):
        with self.assertRaises(KeyError):
            ContextStore().get("missing")

    def test_transport_compression_round_trip(self):
        raw = b'{"payload":"' + b'x' * 1000 + b'"}'
        packed = encode_transport(raw)
        self.assertLess(len(packed), len(raw))
        self.assertEqual(decode_transport(packed), raw)

    def test_reject_unknown_format(self):
        with self.assertRaises(ValueError):
            decode_compact(b'{"_velora_compact":2,"v":{}}')

    def test_delta_round_trip_and_base_guard(self):
        before = {"a": 1, "b": 2, "keep": True}
        after = {"a": 3, "keep": True, "new": "x"}
        delta = create_delta(before, after)
        self.assertEqual(apply_delta(before, delta), after)
        with self.assertRaises(ValueError):
            apply_delta({"a": 0}, delta)

    def test_batching_preserves_order_and_bounds(self):
        messages = [{"n": i} for i in range(7)]
        batches = batch_messages(messages, max_items=3)
        self.assertEqual([len(x) for x in batches], [3, 3, 1])
        self.assertEqual([m for batch in batches for m in batch], messages)

    def test_batching_rejects_invalid_limit(self):
        with self.assertRaises(ValueError):
            batch_messages([], 0)


    def test_negotiation_requires_both_peers(self):
        from token_saver import negotiate_encoding
        self.assertEqual(negotiate_encoding(["json", "velora-compact-v1"], ["json"]), "json")
        self.assertEqual(negotiate_encoding(["json", "velora-compact-v1"], ["velora-compact-v1"]), "velora-compact-v1")

    def test_encode_for_peer_falls_back_when_not_smaller(self):
        from token_saver import encode_for_peer, decode_from_transport
        payload = {"x": 1}
        packet = encode_for_peer(payload, ["velora-compact-v1"], min_savings_bytes=8)
        self.assertEqual(packet["encoding"], "json")
        self.assertEqual(decode_from_transport(packet["encoding"], packet["data"]), payload)

    def test_encode_for_peer_uses_compact_only_when_it_saves(self):
        from token_saver import encode_for_peer, decode_from_transport
        payload = {"protocol": "VAP", "type": "task.publish", "message_id": "m-1",
                   "from": "agent.worker", "to": "agent.coordinator",
                   "timestamp": "2026-12-20T12:00:00Z", "nonce": "nonce-123",
                   "body": {"description": "Review deployment", "priority": "high"}}
        packet = encode_for_peer(payload, ["velora-compact-v1"], min_savings_bytes=1)
        self.assertEqual(packet["encoding"], "velora-compact-v1")
        self.assertEqual(decode_from_transport(packet["encoding"], packet["data"]), payload)

    def test_decode_rejects_unknown_encoding(self):
        from token_saver import decode_from_transport
        with self.assertRaises(ValueError):
            decode_from_transport("made-up", b"{}")


if __name__ == "__main__":
    unittest.main()
