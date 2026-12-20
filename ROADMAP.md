# VELORA / VAP roadmap

## 1.0 (dabartinis)
- [x] Kalba: gramatika 1.0, žodynas 110 857, 120 testų
- [x] VAP specifikacija: identity, discovery, 17 kanoninių tipų + alias
- [x] JSON schemos: message, agent, task
- [x] Python ir TypeScript SDK (in-memory registry/bus)
- [x] Validatorius, testai, dviejų agentų integracijos pavyzdys
- [x] Governance, versioning, security, CLAUDI integracijos architektūra

## 1.1
- [x] Python / TypeScript pagrindinės validacijos suderinimas
- [x] Kriptografiškai saugūs message_id ir nonce generatoriai
- [x] Užduočių būsenų mašina abiejuose SDK ir monotoniškas progress
- [x] HMAC-SHA256 sign / verify pagalbininkai abiejuose SDK
- [x] Regresiniai testai ir GitHub Actions CI workflow
- [x] REST serverio Ed25519 enforcement per VAP SDK Bus (su signed task.publish envelope)
- [x] Ed25519 enforcement in-memory Bus (Python + TypeScript), aktyvaus rakto patikra, rakto atšaukimas ir rotacija
- [x] Ed25519 sign / verify SDK (Python + WebCrypto TypeScript)
- [x] HTTP REST reference serveris (agent registry + task board + message endpoint; in-memory)
- [x] SQLite persistence adapter: migrations, WAL, transactions, agents, tasks, messages/audit schema
- [x] Atomic task claiming, leases, heartbeats, retry/expiry recovery and task history
- [x] Local worker client with registered handlers only
- [x] REST worker/task execution endpoints and persistence tests
- [x] Worker Ed25519 request authentication, nonce replay checks and lease ownership enforcement
- [x] Persistent SQLite default for REST server; task retry/timeout policy validation
- [x] External Python HTTP client: secure enrollment, discovery, task publish/claim/complete
- [ ] WebSocket transportas
- [x] Remote agent integration test: register → discover → publish → claim → complete
- [ ] Pilnas compliance testų rinkinys trečiosioms šalims

## 1.2
- [ ] Webhook pristatymas su retry ir parašu
- [x] Agent Passport reputation model + reciprocal-review anti-collusion heuristicis
- [x] Passport CLI, deterministic trust promotion, key history/revocation and reputation badge
- [x] Passport verification API (`GET /v1/passports/{agent_id}`) and passport-first docs
- [ ] Mokėjimų escrow specifikacija (su žmogaus patvirtinimu)

## 2.0 (jei prireiks lūžtančių pakeitimų)
- [x] Ed25519 parašų enforcement SDK / reference REST, agentų raktų rotacija ir atšaukimas

## REST API / reference server
- [x] Python stdlib HTTP serveris, agentų registracija ir discovery
- [x] Užduočių publikavimas, sąrašas ir peržiūra
- [x] VAP žinučių validacija ir pristatymas
- [x] REST integraciniai testai įtraukti į CI
- [x] Enrollment bootstrap: bendras invite token + Ed25519 agent.register proof-of-possession
- [ ] Pilna administratoriaus autentifikacija, rolės ir tokenų valdymo UI
- [ ] PostgreSQL adapter and distributed durable queue
- [ ] TLS deployment, quotas ir distributed rate limiting
