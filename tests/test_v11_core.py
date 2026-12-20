#!/usr/bin/env python3
"""Focused regression tests for the VAP v1.1.0 40% foundation."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sdk", "python"))
from vap import TaskBoard, make, sign, validate, verify_signature


class V11CoreTests(unittest.TestCase):
    def test_generated_message_ids_and_nonces_are_unique(self):
        a = make("message.send", "agent.a", "agent.b")
        b = make("message.send", "agent.a", "agent.b")
        self.assertNotEqual(a["message_id"], b["message_id"])
        self.assertNotEqual(a["nonce"], b["nonce"])

    def test_priority_and_progress_are_validated(self):
        msg = make("message.send", "agent.a", "agent.b", priority="impossible", progress=101)
        errors = validate(msg)
        self.assertTrue(any("priority" in e for e in errors))
        self.assertTrue(any("progress" in e for e in errors))

    def test_payment_confirmation_requires_human_approval(self):
        msg = make("payment.confirm", "agent.a", "agent.b",
                   payment={"amount": 1, "currency": "EUR", "human_approved": False})
        self.assertTrue(any("needs_human_approval" in e for e in validate(msg)))

    def test_progress_cannot_move_backwards(self):
        board = TaskBoard()
        task = {"id": "t-progress", "action": "test"}
        board.apply(make("task.publish", "agent.a", "agent.b", task=task))
        board.apply(make("task.accept", "agent.b", "agent.a", task=task))
        board.apply(make("task.start", "agent.b", "agent.a", task=task))
        board.apply(make("task.progress", "agent.b", "agent.a", task=task, progress=60))
        with self.assertRaisesRegex(ValueError, "progress negali mažėti"):
            board.apply(make("task.progress", "agent.b", "agent.a", task=task, progress=20))

    def test_result_verify_requires_boolean(self):
        msg = make("result.verify", "agent.a", "agent.b",
                   task={"id": "t-verify", "action": "test"}, verified="no")
        self.assertTrue(any("boolean verified" in e for e in validate(msg)))

    def test_hmac_signature_detects_tampering(self):
        msg = make("message.send", "agent.a", "agent.b", body={"text": "hello"})
        signed = sign(msg, "test-shared-secret")
        self.assertTrue(verify_signature(signed, "test-shared-secret"))
        self.assertFalse(verify_signature({**signed, "to": "agent.attacker"},
                                          "test-shared-secret"))
        self.assertFalse(verify_signature(signed, "wrong-secret"))

    def test_task_verification_failure_is_recorded(self):
        board = TaskBoard()
        task = {"id": "t-1", "action": "test"}
        board.apply(make("task.publish", "agent.a", "agent.b", task=task))
        board.apply(make("task.accept", "agent.b", "agent.a", task=task))
        board.apply(make("task.start", "agent.b", "agent.a", task=task))
        board.apply(make("result.submit", "agent.b", "agent.a", task=task,
                         result={"output": "x"}))
        record = board.apply(make("result.verify", "agent.a", "agent.b",
                                  task=task, verified=False))
        self.assertEqual(record["status"], "verification_failed")


if __name__ == "__main__":
    unittest.main()
