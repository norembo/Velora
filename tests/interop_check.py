#!/usr/bin/env python3
"""TS <-> Python interoperabilumas: Python sukuria žinutę, TS validuoja ir atvirkščiai."""
import json, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sdk", "python"))
from vap import make, validate

msg = make("task.offer", "agent.client", "agent.worker",
           task={"id":"task-001","action":"translate","input":"Hello world"})
with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
    json.dump(msg, f); path = f.name
ts = f"""
import {{ validate, make }} from "{os.path.abspath('sdk/typescript/vap.ts')}";
import {{ readFileSync }} from "fs";
const msg = JSON.parse(readFileSync("{path}", "utf8"));
console.log("TS validates Python message:", validate(msg).length === 0 ? "OK" : validate(msg));
console.log(JSON.stringify(make("result.submit","agent.worker","agent.client",
  {{ reply_to: msg.message_id, task: {{id:"task-001",action:"translate"}},
     result: {{output:"Uloseta emuta"}} }})));
"""
out = subprocess.run(["node","--experimental-strip-types","--input-type=module","-e",ts],
                     capture_output=True, text=True)
print(out.stdout.strip(), out.stderr.strip())
ts_msg = json.loads(out.stdout.strip().splitlines()[-1])
print("Python validates TS message:", "OK" if not validate(ts_msg) else validate(ts_msg))
