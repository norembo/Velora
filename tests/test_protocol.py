import json, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sdk", "python"))
from vap import (validate, validate_agent, make, sign, verify_signature,
                 Agent, Registry, Bus, TaskBoard, ReplayGuard, CANONICAL_TYPES)

class TestSchema(unittest.TestCase):
    def test_all_canonical_types_known(self):
        self.assertEqual(len(CANONICAL_TYPES), 17)
    def test_schemas_are_valid_json(self):
        for f in ("MESSAGE_SCHEMA.json","AGENT_SCHEMA.json","TASK_SCHEMA.json"):
            path = os.path.join(os.path.dirname(__file__), "..", "protocol", f)
            with open(path) as fh:
                schema = json.load(fh)
            self.assertIn("properties", schema)
    def test_invalid_message(self):
        self.assertTrue(validate({"protocol":"VAP"}))
    def test_unknown_type(self):
        m = make("task.explode", "agent.a", "agent.b")
        self.assertTrue(any("invalid_input" in e for e in validate(m)))
    def test_version_compat(self):
        m = make("ping", "agent.a", "agent.b"); m["version"] = "2.0"
        self.assertTrue(any("unsupported_version" in e for e in validate(m)))
        m["version"] = "1.1"; self.assertEqual(validate(m), [])
    def test_alias_warning(self):
        w = []
        m = make("task.result", "agent.a", "agent.b", result={"output":"x"})
        self.assertEqual(validate(m, w), []); self.assertTrue(w)
    def test_payment_needs_human(self):
        m = make("payment.confirm", "agent.a", "agent.b",
                 payment={"amount":10,"currency":"EUR"})
        self.assertTrue(validate(m))
        m["payment"]["human_approved"] = True
        self.assertEqual(validate(m), [])

class TestIdentityDiscovery(unittest.TestCase):
    def test_register_and_discover(self):
        bus = Bus()
        Agent("agent.worker", "Worker", ["translate"], bus)
        Agent("agent.other", "Other", ["summarize"], bus)
        found = bus.registry.discover("translate")
        self.assertEqual([a["id"] for a in found], ["agent.worker"])
    def test_invalid_agent(self):
        self.assertTrue(validate_agent({"id":"worker"}))
        with self.assertRaises(ValueError):
            Registry().register({"id":"worker"})

class TestAuthSecurity(unittest.TestCase):
    def test_hmac_signature(self):
        m = sign(make("message.send", "agent.a", "agent.b", body="labas"), "secret")
        self.assertTrue(verify_signature(m, "secret"))
        self.assertFalse(verify_signature(m, "wrong"))
        m["body"] = "pakeista"
        self.assertFalse(verify_signature(m, "secret"))
    def test_replay(self):
        bus = Bus(); Agent("agent.b", "B", [], bus)
        a = Agent("agent.a", "A", [], bus)
        m = make("message.send", "agent.a", "agent.b", body="x")
        bus.send(m)
        with self.assertRaises(ValueError): bus.send(m)

class TestTaskLifecycle(unittest.TestCase):
    def test_valid_sequence(self):
        board = TaskBoard()
        for t in ("task.offer","task.accept","task.start","task.progress",
                  "result.submit","result.verify"):
            board.apply(make(t, "agent.a", "agent.b",
                             task={"id":"t1","action":"translate"}))
        self.assertEqual(board.tasks["t1"]["status"], "verified")
    def test_invalid_transition(self):
        board = TaskBoard()
        with self.assertRaises(ValueError):
            board.apply(make("result.submit", "agent.a", "agent.b",
                             task={"id":"t1","action":"translate"},
                             result={"output":"x"}))

class TestIntegrationTwoAgents(unittest.TestCase):
    def test_discover_publish_accept_execute_verify(self):
        bus = Bus()
        worker = Agent("agent.worker", "Worker", ["translate"], bus)
        worker.on("translate", lambda task: "Uloseta emuta")
        client = Agent("agent.client", "Client", [], bus)
        # A discovers B
        found = client.discover("translate")
        self.assertEqual(found[0]["id"], "agent.worker")
        # A publishes/offers, B accepts, executes, submits
        client.send("task.offer", "agent.worker",
                    task={"id":"task-001","action":"translate",
                          "input":"Hello world","output_language":"velora",
                          "verification_criteria":["output is VELORA text"]})
        types = [m["type"] for m in client.inbox]
        self.assertEqual(types, ["task.accept","task.start","result.submit"])
        result = client.inbox[-1]["result"]["output"]
        self.assertEqual(result, "Uloseta emuta")
        # A verifies
        client.send("result.verify", "agent.worker", verified=True,
                    task={"id":"task-001","action":"translate"})
        self.assertEqual(worker.inbox[-1]["type"], "result.verify")
    def test_unknown_action_rejected(self):
        bus = Bus()
        Agent("agent.worker", "Worker", ["translate"], bus)
        client = Agent("agent.client", "Client", [], bus)
        client.send("task.offer", "agent.worker",
                    task={"id":"t2","action":"fly"})
        self.assertEqual(client.inbox[-1]["type"], "task.reject")
        self.assertEqual(client.inbox[-1]["error"]["code"], "unknown_action")

if __name__ == "__main__":
    unittest.main()
