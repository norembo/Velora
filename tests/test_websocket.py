import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, os.path.join(ROOT, "sdk", "python"))
sys.path.insert(0, os.path.join(ROOT, "server"))

from rest import VAPApplication
from vap import make, sign_ed25519
from websocket import _challenge_message, _verify_challenge_response


def keypair():
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.hazmat.primitives import serialization
    private = Ed25519PrivateKey.generate()
    private_pem = private.private_bytes(serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8, serialization.NoEncryption()).decode()
    public_pem = private.public_key().public_bytes(serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo).decode()
    return private_pem, public_pem


class WebSocketAuthTests(unittest.TestCase):
    def setUp(self):
        self.app = VAPApplication(require_signatures=True)
        self.private, self.public = keypair()
        self.agent_id = "agent.websocket_test"
        self.app.registry.register({
            "id": self.agent_id, "name": "WebSocket test", "version": "1.0",
            "capabilities": ["test"], "protocol_versions": ["1.0"],
            "public_key": self.public, "status": "active",
        })

    def tearDown(self):
        self.app.close()

    def test_valid_one_time_challenge_proof(self):
        challenge = "random-one-time-challenge"
        proof = sign_ed25519(_challenge_message(self.agent_id, challenge), self.private)
        self.assertTrue(_verify_challenge_response(
            self.app, self.agent_id, challenge, proof))

    def test_non_object_auth_body_is_rejected(self):
        proof = sign_ed25519(
            {**_challenge_message(self.agent_id, "challenge"), "body": "not-an-object"},
            self.private)
        self.assertFalse(_verify_challenge_response(
            self.app, self.agent_id, "challenge", proof))

    def test_wrong_challenge_is_rejected(self):
        proof = sign_ed25519(_challenge_message(self.agent_id, "other"), self.private)
        self.assertFalse(_verify_challenge_response(
            self.app, self.agent_id, "expected", proof))

    def test_wrong_agent_identity_is_rejected(self):
        proof = sign_ed25519(_challenge_message("agent.other", "challenge"), self.private)
        self.assertFalse(_verify_challenge_response(
            self.app, self.agent_id, "challenge", proof))

    def test_tampered_proof_is_rejected(self):
        proof = sign_ed25519(_challenge_message(self.agent_id, "challenge"), self.private)
        proof["body"]["websocket_challenge"] = "tampered"
        self.assertFalse(_verify_challenge_response(
            self.app, self.agent_id, "challenge", proof))

    def test_suspended_agent_is_rejected(self):
        self.app.registry.agents[self.agent_id]["status"] = "suspended"
        proof = sign_ed25519(_challenge_message(self.agent_id, "challenge"), self.private)
        self.assertFalse(_verify_challenge_response(
            self.app, self.agent_id, "challenge", proof))


    def test_compact_capability_is_inside_signed_challenge_proof(self):
        from token_saver import encode_compact, decode_compact
        challenge = "capability-negotiation-challenge"
        envelope = make("message.send", self.agent_id, "agent.velora",
                        body={"websocket_challenge": challenge,
                              "capabilities": ["velora-compact-v1"]})
        proof = sign_ed25519(envelope, self.private)
        self.assertTrue(_verify_challenge_response(
            self.app, self.agent_id, challenge, proof))
        # Compact wire representation is lossless; signature verifies after decode.
        restored = decode_compact(encode_compact(proof))
        from vap import verify_ed25519
        self.assertTrue(verify_ed25519(restored, self.public))
        self.assertEqual(restored, proof)


if __name__ == "__main__":
    unittest.main()
