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
- [ ] Parašų privalomumo enforcement transporto / serverio sluoksnyje
- [x] Ed25519 enforcement in-memory Bus (Python + TypeScript), aktyvaus rakto patikra, rakto atšaukimas ir rotacija
- [x] Ed25519 sign / verify SDK (Python + WebCrypto TypeScript)
- [ ] HTTP REST reference serveris (registry + task board)
- [ ] WebSocket transportas
- [ ] Pilnas compliance testų rinkinys trečiosioms šalims

## 1.2
- [ ] Webhook pristatymas su retry ir parašu
- [x] Agent Passport reputation model + reciprocal-review anti-collusion heuristicis
- [ ] Mokėjimų escrow specifikacija (su žmogaus patvirtinimu)

## 2.0 (jei prireiks lūžtančių pakeitimų)
- [ ] Privalomi parašai, agentų registras su raktų rotacija
