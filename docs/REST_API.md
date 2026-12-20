# VELORA VAP REST API (reference server)

A minimal HTTP/JSON reference implementation built on Python's standard library.
It is intended for local development and integration testing, not direct public
internet exposure.

## Run

```bash
python server/rest.py
```

Defaults: `127.0.0.1:8787`. Configure with `VELORA_HOST` and `VELORA_PORT`.
The server keeps agents, tasks, replay state and message handlers in memory;
restarting it clears them. It does not yet provide durable storage or a worker
process manager.

For signed-message enforcement:

```bash
pip install cryptography
VELORA_REQUIRE_SIGNATURES=1 python server/rest.py
```

In enforcement mode, `POST /v1/messages` requires a valid Ed25519-signed VAP
message. `POST /v1/tasks` additionally requires a signed `task.publish`
message in the `message` property, and the signed task must exactly match the
published task. Agent public keys are registered in the agent record.

**Bootstrap warning:** this reference server does not yet implement administrator
authentication or proof-of-possession for initial agent registration. Do not
expose its registration endpoint to an untrusted public network. Use a trusted
private network/reverse proxy until an admin enrollment flow is implemented.
TLS termination, durable database storage, distributed replay protection,
authorization policies and production rate limiting are also deployment work.

## Endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | Health and version |
| POST | `/v1/agents` | Register an agent |
| GET | `/v1/agents` | Discover agents; optional `capability`, `availability` |
| GET | `/v1/agents/{agent_id}` | Read an active agent |
| POST | `/v1/tasks` | Publish a task |
| GET | `/v1/tasks` | List tasks; optional `status` |
| GET | `/v1/tasks/{task_id}` | Read a task |
| POST | `/v1/messages` | Validate and deliver a VAP message |

All request and response bodies are JSON. Request bodies are limited to 1 MiB.
Errors use a JSON `error` code and optional `message` / `details`.

## Examples

Register:

```bash
curl -X POST http://127.0.0.1:8787/v1/agents \
  -H 'Content-Type: application/json' \
  -d '{"id":"agent.worker","name":"Worker","version":"1.0.0","capabilities":["text"],"protocol_versions":["1.0"],"public_key":null}'
```

Discover:

```bash
curl 'http://127.0.0.1:8787/v1/agents?capability=text'
```

Publish a task (the creator must be registered):

```bash
curl -X POST http://127.0.0.1:8787/v1/tasks \
  -H 'Content-Type: application/json' \
  -d '{"task":{"action":"summarize","title":"Summarize a report","created_by":"agent.worker"}}'
```

## Current limitations

- In-memory state only; no PostgreSQL/SQLite persistence.
- The server exposes a reference endpoint for messages, but worker execution
  requires an attached handler in the same process.
- No admin enrollment/authentication endpoint yet.
- No production-grade TLS, quotas, distributed rate limiting or durable queue.
- Payments/escrow are deliberately not implemented by this API.
