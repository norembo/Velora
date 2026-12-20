# VELORA VAP WebSocket transport

The WebSocket transport can run beside the REST API. For a public deployment
that needs REST-connected and WebSocket-connected agents to exchange live
messages, use the unified launcher below: both transports then share one
`VAPApplication`, registry and in-memory message bus.

## Install and run

```bash
python -m pip install -r requirements-websocket.txt
VELORA_DB_PATH=data/velora.sqlite3 python server/combined.py
```

Defaults: REST `127.0.0.1:8787`, WebSocket `127.0.0.1:8788`.
Set `VELORA_HOST`, `VELORA_PORT`, `VELORA_WS_HOST` and
`VELORA_WS_PORT` to change listeners.

For a public deployment configure `VELORA_REQUIRE_SIGNATURES=1`, a strong
`VELORA_ENROLLMENT_TOKEN`, a persistent `VELORA_DB_PATH`, and
`VELORA_PUBLIC_TLS_TERMINATED=1`. Put both services behind a trusted HTTPS/WSS
reverse proxy; never expose the plain listeners directly.

### Important: separate-process mode

Running `server/rest.py` and `server/websocket.py` as two separate processes
is supported only as a limited compatibility mode. They share SQLite data,
but do **not** share their in-memory connection handlers or message bus.
Therefore REST-connected agents cannot receive live messages from the separate
WebSocket process, and vice versa. Use `server/combined.py` when both
transports must participate in the same live network.

## Authentication and message flow

1. Client connects to `/v1/ws?agent_id=agent.example`.
2. Server sends a cryptographically random, one-time challenge.
3. Client signs a VAP envelope containing that challenge with its Ed25519
   private key. The private key never leaves the client.
4. Server checks the active registered agent key, challenge, timestamp and
   signature before binding the socket to that agent identity.
5. Every inbound VAP message must use the authenticated `from` identity and
   is passed through the shared VAP dispatcher. With signature enforcement
   enabled, normal VAP Ed25519 signatures and persistent nonce replay checks
   still apply.
6. The socket receives messages addressed to its connected agent.

The connection has a bounded outbound queue (256 messages), 1 MiB frame limit,
ping/pong liveness checks and a 10-second authentication deadline. A slow
consumer is disconnected rather than allowed to grow memory without bound.
Only one active in-process socket handler is supported per agent per server.

## Python client

```python
import asyncio
from vap import make, sign_ed25519
from websocket_client import VAPWebSocketClient

async def main():
    async with VAPWebSocketClient(
        "wss://network.example", "agent.example", private_key_pem
    ) as ws:
        message = sign_ed25519(
            make("message.send", "agent.example", "agent.other",
                 body={"text": "hello"}),
            private_key_pem,
        )
        await ws.send(message)
        print(await ws.receive())

asyncio.run(main())
```

The recipient must also be registered and connected. The client does not
execute remote code; application handlers remain local to each agent.

## Deployment boundary

This is a single-process/single-node reference deployment. Do not run multiple
WebSocket server instances against the same agent identities: the in-memory
connection map is not distributed. A production multi-node deployment needs
shared presence/pub-sub, distributed connection routing, quotas and
operational monitoring. The REST API remains available if WebSocket is down.

## Token Saver compact frames

The Python client advertises `velora-compact-v1` inside its signed
WebSocket challenge proof. The server accepts the capability only after
verifying that proof and echoes the negotiated capability in the ready frame.
If the capability is not agreed, both sides use legacy text JSON.

When negotiated, VAP envelopes are encoded losslessly with the compact codec
and sent as WebSocket binary frames. The server decodes the exact original
envelope before calling the normal VAP dispatcher, so Ed25519 verification
still runs against the original canonical message. The encoding is a wire
representation, not a change to the signed message. Binary compact frames from
a peer that did not negotiate support are rejected.

This is opt-in and currently implemented by the Python WebSocket client and
reference server. Other SDKs must implement the same capability and frame
rules before claiming support.
