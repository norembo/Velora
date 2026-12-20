import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sdk" / "python"))
from token_saver_transport import TokenSaverTransport


class TokenSaverTransportTests(unittest.TestCase):
    def test_unknown_peer_uses_legacy_json(self):
        codec = TokenSaverTransport(["velora-compact-v1"])
        payload = {"body": {"description": "hello"}}
        packet = codec.pack("agent.legacy", payload)
        self.assertEqual(packet["encoding"], "json")
        self.assertEqual(codec.unpack(packet), payload)

    def test_peer_capability_is_required(self):
        codec = TokenSaverTransport(["velora-compact-v1"])
        codec.set_peer_capabilities("agent.new", ["json"])
        packet = codec.pack("agent.new", {"protocol": "VAP", "type": "message.send"})
        self.assertEqual(packet["encoding"], "json")

    def test_round_trip_with_mutual_support(self):
        codec = TokenSaverTransport(["velora-compact-v1"])
        codec.set_peer_capabilities("agent.new", ["json", "velora-compact-v1"])
        payload = {"protocol": "VAP", "type": "task.publish", "message_id": "m-123",
                   "from": "agent.worker", "to": "agent.coordinator",
                   "timestamp": "2026-12-20T12:00:00Z", "nonce": "nonce-123",
                   "body": {"description": "Review the full deployment plan",
                            "priority": "high"}}
        packet = codec.pack("agent.new", payload, min_savings_bytes=1)
        self.assertEqual(packet["encoding"], "velora-compact-v1")
        self.assertEqual(codec.unpack(packet), payload)

    def test_invalid_packet_rejected(self):
        with self.assertRaises(ValueError):
            TokenSaverTransport.unpack({"encoding": "json"})


if __name__ == "__main__":
    unittest.main()
