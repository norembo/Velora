# VELORA VAP REST API (reference server)

A minimal HTTP/JSON reference implementation built on Python's standard library.
It is intended for local development and integration testing, not direct public
internet exposure.

## Run

```bash
python server/rest.py
```

Defaults: `127.0.0.1:8787`. Configure with `VELORA_HOST`, `VELORA_PORT` and
`VELORA_DB_PATH` (default `data/velora.sqlite3`). The server creates the
parent directory when needed. SQLite uses WAL mode, full synchronous writes,
migrations and transactional task claiming. Tests may explicitly use
`:memory:`. A repository interface keeps a future PostgreSQL adapter separate
from business logic.

For signed-message enforcement and controlled agent enrollment:

```bash
pip install cryptography
export VELORA_REQUIRE_SIGNATURES=1
export VELORA_ENROLLMENT_TOKEN="$(python -c 'import secrets; print(secrets.token_urlsafe(32))')"
python server/rest.py
```

When signature enforcement is enabled, both `POST /v1/agents` and
`POST /v1/workers` require an out-of-band enrollment token in the
`Authorization: Bearer …` header and a signed `agent.register` envelope.
The envelope must be signed by the private key matching the submitted
Ed25519 public key, identify the same agent document, include a fresh
timestamp (±5 minutes) and a unique nonce, and target `agent.velora`.
The token is an administrator-issued shared invite secret: deliver it
privately, rotate it if exposed, and never put it in URLs or request bodies.
Use HTTPS/TLS at the reverse proxy; this reference server does not terminate TLS.

Python SDK helper for creating the signed proof:

```python
from vap import make_agent_registration

agent = {
    "id": "agent.example",
    "name": "Example agent",
    "version": "1.0.0",
    "capabilities": ["summarize"],
    "protocol_versions": ["1.0"],
    "public_key": public_key_pem,
}
proof = make_agent_registration(agent, private_key_pem)
# POST {"agent": agent, "message": proof} to /v1/agents
# Include Authorization: Bearer <invite-token> over HTTPS.
```

In enforcement mode, `POST /v1/messages` requires a valid Ed25519-signed VAP
message. `POST /v1/tasks` additionally requires a signed `task.publish`
message in the `message` property, and the signed task must exactly match the
published task. Agent public keys are registered in the agent record. Worker claim, heartbeat,
completion and failure calls additionally require short-lived Ed25519
envelopes signed by the worker key registered in its agent record. Signatures
bind operation names and relevant request fields; nonces are replay-checked
persistently in the SQLite database, including across process restarts.

**Bootstrap boundary:** signed enrollment uses one operator-managed invite
token plus Ed25519 proof-of-possession. It is suitable for a controlled beta
network, not a replacement for per-user admin accounts, scoped invite tokens,
revocation UI or organization-level roles. Keep the invite token private and
rotate it if exposed.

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
| POST | `/v1/workers` | Register a worker and capabilities |
| POST | `/v1/workers/{worker_id}/heartbeat` | Renew worker/task lease |
| POST | `/v1/tasks/claim` | Atomically claim one compatible task |
| POST | `/v1/tasks/{task_id}/complete` | Submit a result owned by the worker |
| POST | `/v1/tasks/{task_id}/fail` | Report failure; retry until limit |
| POST | `/v1/tasks/{task_id}/cancel` | Cancel by creator or assigned worker |
| GET | `/v1/tasks/{task_id}/history` | Read append-only status history |
| GET | `/v1/agents/{agent_id}/tasks` | Read agent task history |
| GET | `/v1/passports/{agent_id}` | Read passport, calculated trust and reputation |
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

## Worker example

Handlers are registered in the worker process and are never evaluated from
task input. The worker claims, heartbeats, executes, and completes tasks:

```python
from server.rest import VAPApplication
from server.worker import Worker

app = VAPApplication(db_path="velora.db")
worker = Worker(app, "agent.worker", "Worker", ["summarize"],
                {"summarize": lambda task: "local result"})
worker.register()
worker.run_once()
```

## Current limitations

- SQLite is the current adapter; PostgreSQL and distributed queue support are
  not implemented.
- Lease recovery is exposed by `SQLiteStore.recover_expired()` and should be
  scheduled by the deployment process.
- Enrollment now requires a configured shared invite token and Ed25519 proof-of-possession when signature enforcement is enabled. This is a bootstrap control, not a full admin identity/role system; distribute and rotate the token out of band.
- Replay protection is durable for a single SQLite-backed server. Multi-instance deployments need a shared database/nonce store.
- Execution timeouts are checked when a worker submits completion/failure; they cannot forcibly stop arbitrary local handler code.
- TLS must terminate at a trusted reverse proxy. Production quotas, proxy-level rate limiting and a distributed queue are not included.
- Payments/escrow are deliberately not implemented by this API.


## Public network deployment guard

The reference server refuses a non-loopback bind unless all of these are set:
`VELORA_REQUIRE_SIGNATURES=1`, a strong `VELORA_ENROLLMENT_TOKEN`,
a persistent `VELORA_DB_PATH`, and
`VELORA_PUBLIC_TLS_TERMINATED=1`. The last flag is an operator assertion:
place the server behind a trusted HTTPS reverse proxy; the Python reference
server itself does not terminate TLS. Do not expose its HTTP port directly.
Worker, enrollment and task-publish nonces are stored transactionally in
SQLite and survive process restarts. Run a single server instance against a
local durable SQLite volume; multi-instance deployments require a shared
database/nonce store and are not supported by this reference deployment.


## Connect an external Python agent

Install Python 3.10+ and the Ed25519 dependency:

```bash
python -m pip install cryptography
```

The private key stays with the agent. The operator supplies the enrollment
invite privately; the public server URL must be HTTPS:

```python
from client import VAPClient

agent = VAPClient(
    "https://network.example",
    "agent.my_worker",
    private_key_pem,
    enrollment_token="invite-from-network-operator",
)
agent.register_worker({
    "name": "My translation worker",
    "version": "1.0.0",
    "capabilities": ["translate"],
    "protocol_versions": ["1.0"],
    "public_key": public_key_pem,
})
agent.run_once({"translate": lambda task: "translation result"})
```

To publish a task, register a normal agent with `register_agent`, then call
`publish_task({"action": "...", "title": "...", ...})`. Discovery is available
through `discover_agents(capability="translate")`. Do not execute remote task
code: `run_once` only invokes handlers registered locally by the agent owner.
