#!/usr/bin/env python3
"""VAP scenarijus: A discovers B -> publish/offer -> accept -> execute
-> submit -> verify. Paleidimas: python3 examples/agent_scenario.py"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sdk", "python"))
from vap import Agent, Bus

bus = Bus()
worker = Agent("agent.worker", "Worker", ["translate"], bus)
worker.on("translate", lambda task: "Uloseta emuta")
client = Agent("agent.client", "Client", [], bus)

print("1. Discover:", [a["id"] for a in client.discover("translate")])
client.send("task.offer", "agent.worker", task={
    "id": "task-001", "action": "translate", "input": "Hello world",
    "input_language": "en", "output_language": "velora",
    "verification_criteria": ["output is VELORA text"]})
for m in client.inbox:
    print("2-5.", m["type"], json.dumps(m.get("result") or {}, ensure_ascii=False))
verified = client.inbox[-1]["result"]["output"] == "Uloseta emuta"
client.send("result.verify", "agent.worker", verified=verified,
            task={"id": "task-001", "action": "translate"})
print("6. Verified:", verified)
