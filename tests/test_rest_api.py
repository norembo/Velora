import json
import os
import sys
import threading
import unittest
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, os.path.join(ROOT, "sdk", "python"))
sys.path.insert(0, os.path.join(ROOT, "server"))
from rest import VAPApplication, create_server\nfrom vap import make, sign_ed25519


class RestApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = VAPApplication(require_signatures=False)
        cls.httpd = create_server("127.0.0.1", 0, cls.app)
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = "http://127.0.0.1:%d" % cls.httpd.server_address[1]

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()
        cls.thread.join(timeout=2)

    def request(self, method, path, body=None):
        data = None if body is None else json.dumps(body).encode()
        req = urllib.request.Request(self.base + path, data=data, method=method,
            headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=3) as response:
                return response.status, json.loads(response.read())
        except urllib.error.HTTPError as exc:
            return exc.code, json.loads(exc.read())

    def register(self, agent_id):
        return self.request("POST", "/v1/agents", {
            "id": agent_id, "name": agent_id, "version": "1.0.0",
            "capabilities": ["text"], "protocol_versions": ["1.0"],
            "public_key": None, "status": "active"})

    def test_health(self):
        status, body = self.request("GET", "/health")
        self.assertEqual(status, 200)
        self.assertTrue(body["ok"])

    def test_register_and_discover(self):
        status, _ = self.register("agent.rest_test")
        self.assertEqual(status, 201)
        status, body = self.request("GET", "/v1/agents?capability=text")
        self.assertEqual(status, 200)
        self.assertIn("agent.rest_test", [a["id"] for a in body["agents"]])

    def test_publish_and_fetch_task(self):
        self.register("agent.task_owner")
        status, body = self.request("POST", "/v1/tasks", {"task": {
            "action": "summarize", "title": "Test task",
            "created_by": "agent.task_owner"}})
        self.assertEqual(status, 201)
        task_id = body["task"]["id"]
        self.assertEqual(body["task"]["status"], "published")
        status, fetched = self.request("GET", "/v1/tasks/" + task_id)
        self.assertEqual(status, 200)
        self.assertEqual(fetched["task"]["id"], task_id)

    def test_task_requires_registered_creator(self):
        status, body = self.request("POST", "/v1/tasks", {"task": {
            "action": "summarize", "created_by": "agent.unknown"}})
        self.assertEqual(status, 403)
        self.assertEqual(body["error"], "forbidden")

    def test_unknown_route(self):
        status, body = self.request("GET", "/not-a-route")
        self.assertEqual(status, 404)
        self.assertEqual(body["error"], "not_found")


if __name__ == "__main__":
    unittest.main()
