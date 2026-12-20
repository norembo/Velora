#!/usr/bin/env python3
"""VAP 1.0 validatorius ir žinučių kūrėjas. Naudojimas: python3 vap.py failas.json"""
import json, re, sys, uuid
from datetime import datetime, timezone

TYPES = {"ping","pong","capability.query","capability.response","task.offer",
         "task.accept","task.reject","task.progress","task.result","task.error","task.cancel"}

def validate(msg):
    errors = []
    if msg.get("protocol") != "VAP": errors.append("protocol turi būti VAP")
    if msg.get("version") != "1.0": errors.append("version turi būti 1.0")
    for f in ("message_id","type","from","to"):
        if not msg.get(f): errors.append(f"trūksta {f}")
    if msg.get("type") not in TYPES: errors.append(f"nežinomas type: {msg.get('type')}")
    for f in ("from","to"):
        if msg.get(f) and not re.fullmatch(r"agent\.[a-z0-9_-]+", msg[f]):
            errors.append(f"{f} formatas: agent.<vardas>")
    if msg.get("type") == "task.offer":
        t = msg.get("task") or {}
        if not t.get("id") or not t.get("action"): errors.append("task.offer reikia task.id ir task.action")
    if msg.get("type") == "task.result" and "result" not in msg: errors.append("task.result reikia result")
    if msg.get("type") == "task.error":
        e = msg.get("error") or {}
        if not e.get("code") or not e.get("message"): errors.append("task.error reikia error.code ir error.message")
    if msg.get("priority") not in (None,"low","normal","high","urgent"): errors.append("blogas priority")
    return errors

def make(type_, from_, to, reply_to=None, **kw):
    msg = {"protocol":"VAP","version":"1.0","message_id":f"msg-{uuid.uuid4().hex[:8]}",
           "type":type_,"from":from_,"to":to,
           "timestamp":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    if reply_to: msg["reply_to"] = reply_to
    msg.update(kw)
    return msg

if __name__ == "__main__":
    for path in sys.argv[1:]:
        msg = json.load(open(path))
        errs = validate(msg)
        print(path, "OK" if not errs else "KLAIDOS: " + "; ".join(errs))
    sys.exit(0)
