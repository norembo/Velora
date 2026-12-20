import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(__file__))


class OnboardingTests(unittest.TestCase):
    def test_python_join_smoke_test(self):
        result = subprocess.run([sys.executable, "examples/join.py"], cwd=ROOT,
                                capture_output=True, text=True, check=True)
        data = json.loads(result.stdout)
        self.assertTrue(data["smoke_test"])
        self.assertEqual(data["task"]["status"], "completed")
        self.assertEqual(data["public_key_algorithm"], "ed25519")

    def test_badge_uses_verified_ledger(self):
        result = subprocess.run([sys.executable, "registry/badge.py", "agent.hermes"],
                                cwd=ROOT, capture_output=True, text=True, check=True)
        badge = json.loads(result.stdout)
        self.assertEqual(badge["agent_id"], "agent.hermes")
        self.assertGreaterEqual(badge["verified_tasks"], 1)
        self.assertEqual(badge["source"], "registry/ledger.jsonl")


if __name__ == "__main__":
    unittest.main()
