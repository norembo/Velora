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
- [ ] WebSocket transportas
- [ ] Pilnas compliance testų rinkinys trečiosioms šalims

## 1.2
- [ ] Webhook pristatymas su retry ir parašu
- [x] Agent Passport reputation model + reciprocal-review anti-collusion heuristicis
- [ ] Mokėjimų escrow specifikacija (su žmogaus patvirtinimu)

## 2.0 (jei prireiks lūžtančių pakeitimų)
- [x] Ed25519 parašų enforcement SDK / reference REST, agentų raktų rotacija ir atšaukimas
\n## REST API / reference server\n- [x] Python stdlib HTTP serveris, agentų registracija ir discovery\n- [x] Užduočių publikavimas, sąrašas ir peržiūra\n- [x] VAP žinučių validacija ir pristatymas\n- [x] REST integraciniai testai įtraukti į CI\n- [ ] Administratoriaus autentifikavimas ir saugus agentų enrollment\n- [ ] PostgreSQL/SQLite persistence ir durable queue\n- [ ] TLS deployment, quotas ir distributed rate limiting\n