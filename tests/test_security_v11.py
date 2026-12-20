import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "passport"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sdk", "python"))
from passport import Ledger, analyze_collusion, reputation
from vap import sign_ed25519, verify_ed25519, make_agent_registration

class TestAntiCollusion(unittest.TestCase):
    def test_mutual_pair_flagged_and_discounted(self):
        ledger = Ledger.genesis(timestamp="2026-12-20T00:00:00Z")
        for i in range(3):
            ledger.append_outcome(f"a-{i}", "agent.a", "agent.b", "check",
                "verified", timestamp="2026-12-20T01:00:00Z")
            ledger.append_outcome(f"b-{i}", "agent.b", "agent.a", "check",
                "verified", timestamp="2026-12-20T01:00:00Z")
        result = analyze_collusion(ledger.entries)
        self.assertEqual(len(result["flagged_pairs"]), 1)
        rep = reputation(ledger.entries, "agent.a", now="2026-12-20T02:00:00Z")
        self.assertEqual(rep["collusion_adjusted_events"], 3)
        self.assertTrue(rep["collusion_flags"])

    def test_one_way_review_not_flagged(self):
        ledger = Ledger.genesis(timestamp="2026-12-20T00:00:00Z")
        for i in range(4):
            ledger.append_outcome(f"task-{i}", "agent.a", "agent.b", "check",
                "verified", timestamp="2026-12-20T01:00:00Z")
        self.assertEqual(analyze_collusion(ledger.entries)["flagged_pairs"], [])

class TestEd25519(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
            from cryptography.hazmat.primitives import serialization
        except ImportError:
            raise unittest.SkipTest("pip install cryptography")
        cls.private = Ed25519PrivateKey.generate()
        cls.private_pem = cls.private.private_bytes(serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8, serialization.NoEncryption()).decode()
        cls.public_pem = cls.private.public_key().public_bytes(
            serialization.Encoding.PEM,
            serialization.PublicFormat.SubjectPublicKeyInfo).decode()

    def test_sign_verify(self):
        signed = sign_ed25519({"protocol":"VAP","type":"message.send",
            "from":"agent.a","to":"agent.b"}, self.private_pem)
        self.assertTrue(verify_ed25519(signed, self.public_pem))

    def test_agent_registration_helper_signs_identity(self):
        agent = {"id":"agent.sdk_test","name":"SDK test","version":"1",
                 "capabilities":["text"],"protocol_versions":["1.0"],
                 "public_key":self.public_pem}
        proof = make_agent_registration(agent, self.private_pem)
        self.assertEqual(proof["type"], "agent.register")
        self.assertEqual(proof["agent"], agent)
        self.assertTrue(verify_ed25519(proof, self.public_pem))

    def test_tampering_fails(self):
        signed = sign_ed25519({"protocol":"VAP","type":"message.send",
            "from":"agent.a","to":"agent.b"}, self.private_pem)
        signed["to"] = "agent.evil"
        self.assertFalse(verify_ed25519(signed, self.public_pem))


class TestBusEnforcement(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
        from cryptography.hazmat.primitives import serialization
        cls.private = Ed25519PrivateKey.generate()
        cls.private_pem = cls.private.private_bytes(serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8, serialization.NoEncryption()).decode()
        cls.public_pem = cls.private.public_key().public_bytes(
            serialization.Encoding.PEM,
            serialization.PublicFormat.SubjectPublicKeyInfo).decode()

    def setUp(self):
        from vap import Bus, Registry, make
        self.make = make
        self.registry = Registry()
        self.registry.register({"id":"agent.sender","name":"Sender","version":"1",
            "capabilities":[],"protocol_versions":["1.0"],
            "public_key":self.public_pem,"status":"active"})
        self.bus = Bus(self.registry, require_signatures=True)
        self.received = []
        self.bus.attach("agent.receiver", lambda msg: self.received.append(msg))

    def test_unsigned_message_rejected(self):
        with self.assertRaisesRegex(ValueError, "Ed25519 signature required"):
            self.bus.send(self.make("message.send","agent.sender","agent.receiver"))

    def test_valid_signature_delivered(self):
        msg = sign_ed25519(self.make("message.send","agent.sender","agent.receiver"),
                           self.private_pem)
        self.bus.send(msg)
        self.assertEqual(len(self.received), 1)

    def test_tampered_message_rejected(self):
        msg = sign_ed25519(self.make("message.send","agent.sender","agent.receiver"),
                           self.private_pem)
        msg["to"] = "agent.attacker"
        with self.assertRaisesRegex(ValueError, "invalid Ed25519"):
            self.bus.send(msg)

    def test_suspended_sender_rejected(self):
        self.registry.revoke_key("agent.sender")
        with self.assertRaisesRegex(ValueError, "agent_suspended"):
            self.registry.register({"id":"agent.sender","name":"Sender","version":"1",
                "capabilities":[],"protocol_versions":["1.0"],
                "public_key":self.public_pem,"status":"active"})
        msg = sign_ed25519(self.make("message.send","agent.sender","agent.receiver"),
                           self.private_pem)
        with self.assertRaisesRegex(ValueError, "sender is not active"):
            self.bus.send(msg)

if __name__ == "__main__":
    unittest.main()
