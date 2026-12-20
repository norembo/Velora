#!/usr/bin/env python3
"""Authenticated VAP WebSocket transport.

Run beside the REST API. Each socket is bound to one registered agent identity.
The client proves Ed25519 key possession against a one-time server challenge.
All VAP messages are passed through VAPApplication.dispatch, preserving the
REST validation, signature, replay, persistence and recipient checks.
"""
import asyncio
import ipaddress
import json
import os
import secrets
import sys
from datetime import datetime, timezone
from urllib.parse import parse_qs, urlparse

try:
    from websockets.asyncio.server import serve
except ImportError as exc:  # pragma: no cover - environment dependent
    raise SystemExit("WebSocket transport requires: pip install -r requirements-websocket.txt") from exc

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
SDK_PATH = os.path.join(ROOT, "sdk", "python")
if SDK_PATH not in sys.path:
    sys.path.insert(0, SDK_PATH)

from rest import VAPApplication
from vap import make, verify_ed25519
from token_saver import encode_compact, decode_compact

COMPACT_CAPABILITY = "velora-compact-v1"


MAX_MESSAGE_BYTES = 1_048_576
AUTH_TIMEOUT_SECONDS = 10


def _challenge_message(agent_id, challenge):
    """Return the canonical VAP envelope that the client must sign."""
    return make("message.send", agent_id, "agent.velora",
                body={"websocket_challenge": challenge})


def _verify_challenge_response(app, agent_id, challenge, envelope):
    """Validate a fresh, one-time Ed25519 proof for the socket identity."""
    if not isinstance(envelope, dict):
        return False
    agent = app.registry.agents.get(agent_id)
    if not agent or agent.get("status", "active") != "active":
        return False
    body = envelope.get("body")
    if not isinstance(body, dict):
        return False
    if (envelope.get("protocol") != "VAP"
            or envelope.get("type") != "message.send"
            or envelope.get("from") != agent_id
            or envelope.get("to") != "agent.velora"
            or body.get("websocket_challenge") != challenge
            or envelope.get("signature_algorithm") != "ed25519"):
        return False
    try:
        stamp = datetime.fromisoformat(envelope["timestamp"].replace("Z", "+00:00"))
        age = abs((datetime.now(timezone.utc) - stamp).total_seconds())
    except (KeyError, TypeError, ValueError):
        return False
    if age > 60 or not envelope.get("nonce"):
        return False
    return bool(agent.get("public_key") and verify_ed25519(envelope, agent["public_key"]))


async def websocket_handler(socket, app):
    """Authenticate one agent socket and bridge messages through the VAP bus."""
    parsed = urlparse(socket.request.path)
    if parsed.path != "/v1/ws":
        await socket.close(code=1008, reason="unknown endpoint")
        return
    params = parse_qs(parsed.query)
    agent_id = (params.get("agent_id") or [""])[0]
    if not agent_id or len(agent_id) > 128:
        await socket.close(code=1008, reason="agent_id required")
        return
    agent = app.registry.agents.get(agent_id)
    if not agent or agent.get("status", "active") != "active":
        await socket.close(code=1008, reason="unknown or inactive agent")
        return
    challenge = secrets.token_urlsafe(32)
    await socket.send(json.dumps({"type": "vap.websocket.challenge",
                                  "challenge": challenge}, separators=(",", ":")))
    try:
        raw = await asyncio.wait_for(socket.recv(), timeout=AUTH_TIMEOUT_SECONDS)
        if not isinstance(raw, str) or len(raw.encode("utf-8")) > MAX_MESSAGE_BYTES:
            raise ValueError("invalid authentication frame")
        proof = json.loads(raw)
    except (asyncio.TimeoutError, ValueError, json.JSONDecodeError):
        await socket.close(code=1008, reason="authentication failed")
        return
    if not _verify_challenge_response(app, agent_id, challenge, proof):
        await socket.close(code=1008, reason="authentication failed")
        return
    requested = proof["body"].get("capabilities", [])
    peer_capabilities = {item for item in requested
                         if isinstance(item, str)} if isinstance(requested, list) else set()
    use_compact = COMPACT_CAPABILITY in peer_capabilities

    outgoing = asyncio.Queue(maxsize=256)
    loop = asyncio.get_running_loop()

    def deliver(message):
        # Bus callbacks may originate outside this event loop.
        def enqueue():
            if outgoing.full():
                asyncio.create_task(socket.close(code=1013, reason="slow consumer"))
                return
            outgoing.put_nowait(message)
        loop.call_soon_threadsafe(enqueue)

    previous = app.bus.handlers.get(agent_id)
    app.bus.attach(agent_id, deliver)
    await socket.send(json.dumps({"type": "vap.websocket.ready",
                                  "agent_id": agent_id,
                                  "capabilities": [COMPACT_CAPABILITY] if use_compact else ["json"]},
                                 separators=(",", ":")))

    async def writer():
        while True:
            message = await outgoing.get()
            if use_compact:
                await socket.send(encode_compact(message))
            else:
                await socket.send(json.dumps(message, ensure_ascii=False,
                                             separators=(",", ":")))

    writer_task = asyncio.create_task(writer())
    try:
        async for raw in socket:
            if isinstance(raw, bytes):
                if len(raw) > MAX_MESSAGE_BYTES:
                    await socket.close(code=1009, reason="message too large")
                    break
                if not use_compact:
                    await socket.close(code=1003, reason="binary compact format not negotiated")
                    break
                try:
                    message = decode_compact(raw)
                except (ValueError, UnicodeDecodeError):
                    await socket.send(json.dumps({"error": "invalid_compact_payload"}))
                    continue
            else:
                if not isinstance(raw, str) or len(raw.encode("utf-8")) > MAX_MESSAGE_BYTES:
                    await socket.close(code=1009, reason="message too large")
                    break
                try:
                    message = json.loads(raw)
                except (json.JSONDecodeError, ValueError):
                    await socket.send(json.dumps({"error": "invalid_json"}))
                    continue
            try:
                if not isinstance(message, dict):
                    raise ValueError("VAP message must be an object")
            except ValueError:
                await socket.send(json.dumps({"error": "invalid_message"}))
                continue
            if message.get("from") != agent_id:
                await socket.send(json.dumps({"error": "identity_mismatch"}))
                continue
            status, response = app.dispatch("POST", "/v1/messages", {}, {"message": message})
            if status >= 400:
                await socket.send(json.dumps({"error": response.get("error", "request_failed"),
                                              "message": response.get("message", "")},
                                             ensure_ascii=False))
            else:
                await socket.send(json.dumps({"accepted": True,
                                              "message_id": message.get("message_id")},
                                             separators=(",", ":")))
    finally:
        writer_task.cancel()
        try:
            await writer_task
        except asyncio.CancelledError:
            pass
        # Do not detach a newer connection that replaced this socket.
        if app.bus.handlers.get(agent_id) is deliver:
            if previous is None:
                app.bus.handlers.pop(agent_id, None)
            else:
                app.bus.attach(agent_id, previous)


async def run_server(app=None, host=None, port=None):
    host = host or os.getenv("VELORA_WS_HOST", "127.0.0.1")
    port = int(port or os.getenv("VELORA_WS_PORT", "8788"))
    application = app or VAPApplication(
        require_signatures=os.getenv("VELORA_REQUIRE_SIGNATURES", "0") == "1",
        db_path=os.getenv("VELORA_DB_PATH", "data/velora.sqlite3"))
    try:
        public_bind = not ipaddress.ip_address(host).is_loopback
    except ValueError:
        public_bind = host != "localhost"
    if public_bind:
        if not application.bus.require_signatures:
            raise SystemExit("Refusing public WebSocket bind: VELORA_REQUIRE_SIGNATURES=1 required")
        if not application.enrollment_token:
            raise SystemExit("Refusing public WebSocket bind: VELORA_ENROLLMENT_TOKEN required")
        if os.getenv("VELORA_DB_PATH", "data/velora.sqlite3") == ":memory:":
            raise SystemExit("Refusing public WebSocket bind: persistent SQLite required")
        if os.getenv("VELORA_PUBLIC_TLS_TERMINATED") != "1":
            raise SystemExit("Refusing public WebSocket bind: trusted TLS reverse proxy required")
    async with serve(lambda ws: websocket_handler(ws, application), host, port,
                     max_size=MAX_MESSAGE_BYTES, ping_interval=20, ping_timeout=20):
        print(f"VELORA VAP WebSocket listening on ws://{host}:{port}/v1/ws")
        await asyncio.Future()


if __name__ == "__main__":
    try:
        asyncio.run(run_server())
    except KeyboardInterrupt:
        pass
