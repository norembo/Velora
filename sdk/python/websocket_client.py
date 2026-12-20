"""Async WebSocket client for the VELORA VAP transport."""
import json
from datetime import datetime, timezone

try:
    from .vap import make, sign_ed25519
except ImportError:  # support PYTHONPATH=sdk/python
    from vap import make, sign_ed25519


class VAPWebSocketClient:
    """One authenticated WebSocket connection for a registered VAP agent.

    Requires: pip install websockets cryptography
    The private key is used locally to sign the server's one-time challenge.
    """
    def __init__(self, base_url, agent_id, private_key, open_timeout=10):
        self.base_url = base_url.rstrip("/")
        self.agent_id = agent_id
        self.private_key = private_key
        self.open_timeout = open_timeout
        self.socket = None

    async def connect(self):
        try:
            from websockets.asyncio.client import connect
        except ImportError as exc:
            raise RuntimeError("WebSocket client requires: pip install websockets") from exc
        from urllib.parse import quote
        url = self.base_url + "/v1/ws?agent_id=" + quote(self.agent_id, safe="")
        self.socket = await connect(url, open_timeout=self.open_timeout,
                                    max_size=1_048_576, ping_interval=20,
                                    ping_timeout=20)
        challenge_frame = json.loads(await self.socket.recv())
        if challenge_frame.get("type") != "vap.websocket.challenge":
            await self.close()
            raise RuntimeError("VELORA server did not issue an authentication challenge")
        envelope = make("message.send", self.agent_id, "agent.velora",
                        body={"websocket_challenge": challenge_frame["challenge"]})
        await self.socket.send(json.dumps(sign_ed25519(envelope, self.private_key),
                                          separators=(",", ":")))
        ready = json.loads(await self.socket.recv())
        if ready.get("type") != "vap.websocket.ready" or ready.get("agent_id") != self.agent_id:
            await self.close()
            raise RuntimeError("VELORA WebSocket authentication failed")
        return self

    async def send(self, message):
        if self.socket is None:
            raise RuntimeError("connect() must be called first")
        if message.get("from") != self.agent_id:
            raise ValueError("message.from must match the authenticated agent")
        await self.socket.send(json.dumps(message, ensure_ascii=False,
                                           separators=(",", ":")))

    async def receive(self):
        if self.socket is None:
            raise RuntimeError("connect() must be called first")
        return json.loads(await self.socket.recv())

    async def close(self):
        if self.socket is not None:
            await self.socket.close()
            self.socket = None

    async def __aenter__(self):
        return await self.connect()

    async def __aexit__(self, exc_type, exc, tb):
        await self.close()
