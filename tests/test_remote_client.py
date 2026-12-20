import os
import sys
import threading
import unittest

ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, os.path.join(ROOT, "server"))
sys.path.insert(0, os.path.join(ROOT, "sdk", "python"))

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization
from client import VAPClient
from rest import VAPApplication, create_server


def keypair():
    key = Ed25519PrivateKey.generate()
    private = key.private_bytes(serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8, serialization.NoEncryption()).decode()
    public = key.public_key().public_bytes(serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo).decode()
    return private, public


class RemoteAgentTests(unittest.TestCase):
    def test_external_agents_register_discover_publish_and_execute(self):
        app = VAPApplication(require_signatures=True)
        app.enrollment_token = "integration-test-invite"
        server = create_server("127.0.0.1", 0, app)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base_url = "http://127.0.0.1:%s" % server.server_address[1]
        try:
            owner_private, owner_public = keypair()
            worker_private, worker_public = keypair()
            owner = VAPClient(base_url, "agent.remote_owner", owner_private,
                              "integration-test-invite")
            worker = VAPClient(base_url, "agent.remote_worker", worker_private,
                               "integration-test-invite")
            owner.register_agent({"name":"Remote owner", "version":"1.0",
                "capabilities":["publish"], "protocol_versions":["1.0"],
                "public_key":owner_public})
            worker.register_worker({"name":"Remote worker", "version":"1.0",
                "capabilities":["translate"], "protocol_versions":["1.0"],
                "public_key":worker_public})
            discovered = owner.discover_agents("translate")
            self.assertEqual([a["id"] for a in discovered], ["agent.remote_worker"])
            owner.publish_task({"id":"remote-task-1", "action":"translate",
                                "title":"Remote task", "description":"hello"})
            worker.run_once({"translate": lambda task: "translated"})
            completed = owner.list_tasks("completed")
            self.assertEqual(len(completed), 1)
            self.assertEqual(completed[0]["result"], "translated")
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)
            app.close()


if __name__ == "__main__":
    unittest.main()
