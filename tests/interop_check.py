#!/usr/bin/env python3
"""Cross-SDK VAP message and HMAC interoperability test."""
import json, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sdk", "python"))
from vap import make, sign, validate, verify_signature

KEY = "vap-cross-sdk-test-key"
msg = make("task.offer", "agent.client", "agent.worker",
           task={"id": "task-001", "action": "translate", "input": "Hello world"})
signed_python = sign(msg, KEY)

with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
    json.dump(signed_python, f, ensure_ascii=False)
    path = f.name

ts = f"""
import {{ validate, make, sign, verifySignature }} from "{os.path.abspath('sdk/typescript/vap.ts')}";
import {{ readFileSync }} from "node:fs";
const received = JSON.parse(readFileSync("{path}", "utf8"));
const pythonSignatureValid = await verifySignature(received, "{KEY}");
if (!pythonSignatureValid) throw new Error("TypeScript could not verify Python HMAC");
if (validate(received).length) throw new Error(JSON.stringify(validate(received)));
const response = make("result.submit", "agent.worker", "agent.client", {{
  reply_to: received.message_id,
  task: {{ id: "task-001", action: "translate" }},
  result: {{ output: "Uloseta emuta" }}
}});
const signedResponse = await sign(response, "{KEY}");
console.log(JSON.stringify({{ signedResponse, pythonSignatureValid }}));
"""
try:
    out = subprocess.run(
        ["node", "--experimental-strip-types", "--input-type=module", "-e", ts],
        capture_output=True, text=True, check=True
    )
    result = json.loads(out.stdout.strip().splitlines()[-1])
    ts_message = result["signedResponse"]
    assert result["pythonSignatureValid"] is True
    assert not validate(ts_message), validate(ts_message)
    assert verify_signature(ts_message, KEY), "Python could not verify TypeScript HMAC"
    print("Python -> TypeScript message/HMAC: OK")
    print("TypeScript -> Python message/HMAC: OK")
finally:
    os.unlink(path)
