import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sdk" / "python"))
from token_saver import (ContextStore, decode_compact, decode_transport,\n                         encode_compact, encode_transport, content_hash,\n                         create_delta, apply_delta, batch_messages)


class TokenSaverTests(unittest.TestCase):
    def test_round_trip_known_and_unknown_fields(self):
        value = {"protocol": "VAP", "type": "task.publish", "from": "agent.a",
                 "body": {"description": "hello", "custom_field": [1, True, None]}}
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


if __name__ == "__main__":
    unittest.main()
