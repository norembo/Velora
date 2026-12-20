import os
import sys
import tempfile
import threading
import unittest

ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, os.path.join(ROOT, "server"))
from storage import SQLiteStore
from rest import VAPApplication
from worker import Worker


def agent(agent_id, worker=False):
    return {"id": agent_id, "name": agent_id, "version": "1.1.0",
            "capabilities": ["translate"], "protocol_versions": ["1.0"],
            "public_key": None, "status": "active", "availability": "online",
            "trust_level": "unverified", "worker": worker}


class PersistenceTests(unittest.TestCase):
    def test_persists_agents_and_tasks_after_restart(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "velora.db")
            first = VAPApplication(db_path=path)
            first.dispatch("POST", "/v1/agents", {}, agent("agent.owner"))
            status, body = first.dispatch("POST", "/v1/tasks", {}, {"task": {"id": "t1", "action": "translate", "created_by": "agent.owner"}})
            self.assertEqual(status, 201)
            first.close()
            second = VAPApplication(db_path=path)
            self.assertEqual(second.store.get_task("t1")["status"], "published")
            self.assertIsNotNone(second.store.get_agent("agent.owner"))
            second.close()

    def test_only_one_concurrent_claim_succeeds(self):
        store = SQLiteStore()
        store.register_agent(agent("agent.owner"))
        store.register_agent(agent("agent.w1", True))
        store.register_agent(agent("agent.w2", True))
        store.create_task({"id": "t1", "action": "translate", "created_by": "agent.owner"})
        results = []
        def claim(worker_id): results.append(store.claim_task(worker_id, "translate"))
        threads = [threading.Thread(target=claim, args=(x,)) for x in ("agent.w1", "agent.w2")]
        for t in threads: t.start()
        for t in threads: t.join()
        self.assertEqual(sum(r is not None for r in results), 1)

    def test_lease_recovery_and_retry_limit(self):
        store = SQLiteStore()
        store.register_agent(agent("agent.owner"))
        store.create_task({"id": "t1", "action": "translate", "created_by": "agent.owner", "max_retries": 1})
        task = store.claim_task("agent.w1", "translate", lease_seconds=30)
        self.assertIsNotNone(task)
        store._conn.execute("UPDATE tasks SET lease_until='2000-01-01T00:00:00Z' WHERE id='t1'")
        self.assertEqual(store.recover_expired(), ["t1"])
        self.assertEqual(store.get_task("t1")["status"], "expired")

    def test_invalid_task_retry_and_timeout_policy_rejected(self):
        store = SQLiteStore()
        store.register_agent(agent("agent.owner"))
        with self.assertRaises(ValueError):
            store.create_task({"id": "bad-retry", "action": "translate", "created_by": "agent.owner", "max_retries": -1})
        with self.assertRaises(ValueError):
            store.create_task({"id": "bad-timeout", "action": "translate", "created_by": "agent.owner", "timeout_seconds": 0})

    def test_invalid_lease_duration_rejected(self):
        store = SQLiteStore()
        store.register_agent(agent("agent.owner"))
        store.create_task({"id": "lease-check", "action": "translate", "created_by": "agent.owner"})
        with self.assertRaises(ValueError):
            store.claim_task("agent.w1", "translate", lease_seconds=0)

    def test_replay_nonce_is_persistent_and_single_use(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "replay.db")
            first = SQLiteStore(path)
            expiry = 4_000_000_000
            self.assertTrue(first.consume_nonce("enroll", "agent.a", "n1", expiry))
            self.assertFalse(first.consume_nonce("enroll", "agent.a", "n1", expiry))
            first.close()
            second = SQLiteStore(path)
            self.assertFalse(second.consume_nonce("enroll", "agent.a", "n1", expiry))
            self.assertTrue(second.consume_nonce("enroll", "agent.a", "n2", expiry))
            second.close()

    def test_messages_are_persisted(self):
        store = SQLiteStore()
        store.record_message({"message_id": "m1", "from": "agent.a",
                              "to": "agent.b", "type": "message.send"})
        row = store._conn.execute("SELECT message_id FROM messages WHERE message_id='m1'").fetchone()
        self.assertEqual(row["message_id"], "m1")


class WorkerTests(unittest.TestCase):
    def test_worker_executes_only_registered_handler(self):
        app = VAPApplication()
        app.dispatch("POST", "/v1/agents", {}, agent("agent.owner"))
        app.dispatch("POST", "/v1/tasks", {}, {"task": {"id": "t1", "action": "translate", "created_by": "agent.owner"}})
        worker = Worker(app, "agent.worker", "Worker", ["translate"], {"translate": lambda task: "done"})
        worker.register()
        worker.run_once()
        self.assertEqual(app.store.get_task("t1")["status"], "completed")

    def test_unauthorized_completion_rejected(self):
        app = VAPApplication()
        app.dispatch("POST", "/v1/agents", {}, agent("agent.owner"))
        app.dispatch("POST", "/v1/tasks", {}, {"task": {"id": "t1", "action": "translate", "created_by": "agent.owner"}})
        worker = Worker(app, "agent.worker", "Worker", ["translate"], {"translate": lambda task: "done"})
        worker.register(); worker.run_once()
        status, _ = app.dispatch("POST", "/v1/tasks/t1/complete", {}, {"worker_id": "agent.attacker", "task_id": "t1", "result": "bad"})
        self.assertEqual(status, 403)

    def test_secure_worker_claim_requires_valid_signature_and_nonce(self):
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
        from cryptography.hazmat.primitives import serialization
        from vap import sign_ed25519
        key = Ed25519PrivateKey.generate()
        private = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()).decode()
        public = key.public_key().public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo).decode()
        from datetime import datetime, timezone
        app = VAPApplication(require_signatures=True)
        app.enrollment_token = "test-enrollment-token"
        worker_doc = agent("agent.secure_worker", True)
        worker_doc["public_key"] = public
        stamp = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
        registration = sign_ed25519({"protocol":"VAP","version":"1.0",
            "message_id":"msg-worker-enroll","type":"agent.register",
            "from":"agent.secure_worker","to":"agent.velora","nonce":"worker-enroll-1",
            "timestamp":stamp,"agent":worker_doc}, private)
        status, _ = app.dispatch("POST", "/v1/workers", {},
            {"worker":worker_doc, "message":registration})
        self.assertEqual(status, 401)
        status, _ = app.dispatch("POST", "/v1/workers", {},
            {"worker":worker_doc, "message":registration},
            {"Authorization":"Bearer test-enrollment-token"})
        self.assertEqual(status, 201)
        unsigned = {"worker_id": "agent.secure_worker", "action": "translate", "lease_seconds": 30}
        status, _ = app.dispatch("POST", "/v1/tasks/claim", {}, unsigned)
        self.assertEqual(status, 401)
        signed_fields = {"action": "translate", "lease_seconds": 30}
        auth = sign_ed25519({"protocol":"VAP","version":"1.0","message_id":"msg-secure-claim",
            "type":"worker.claim","from":"agent.secure_worker","to":"agent.velora",
            "nonce":"nonce-secure-claim","timestamp":datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00","Z"),
            **signed_fields}, private)
        request = {**unsigned, "auth": auth}
        status, _ = app.dispatch("POST", "/v1/tasks/claim", {}, request)
        self.assertEqual(status, 204)
        status, _ = app.dispatch("POST", "/v1/tasks/claim", {}, request)
        self.assertEqual(status, 401)

    def test_heartbeat_requires_registered_worker(self):
        app = VAPApplication()
        app.dispatch("POST", "/v1/agents", {}, agent("agent.owner"))
        status, _ = app.dispatch("POST", "/v1/workers/agent.owner/heartbeat", {}, {})
        self.assertEqual(status, 403)
        status, _ = app.dispatch("POST", "/v1/tasks/claim", {}, {"worker_id": "agent.owner"})
        self.assertEqual(status, 403)


if __name__ == "__main__":
    unittest.main()
