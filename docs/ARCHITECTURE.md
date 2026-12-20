# VELORA architektūra (auditas, 2026-12-20)

## Esama struktūra
- `language/` — VELORA kalba: gramatika 1.0, žodynas 110 857 įrašai
  (leidimas 1.1, CSV 5 dalys), AI system prompt, validacija, changelog.
- `protocol/` — VAP 1.0 specifikacija, MESSAGE_SCHEMA, TASK_LIFECYCLE, SECURITY.
- `sdk/typescript/`, `sdk/python/` — SDK (validacija, žinučių kūrimas).
- `validator/` — žinučių validatorius (CLI).
- `examples/` — VAP JSON pavyzdžiai + kalbos sakinių pavyzdžiai.
- `tests/` — 120 kalbos testų (VELORA_TESTS.md) + Python testai.
- `GOVERNANCE.md`, `README.md`.

## Komponentų atskyrimas
VELORA kalba (language/) ir VAP protokolas (protocol/) yra atskiri,
bet sąveikaujantys komponentai: VAP žinutės turinys gali būti VELORA
kalba (`language: "velora"`), bet protokolas nuo kalbos nepriklauso.

## Suderinamumas
- Esami žinutės tipai (ping/pong, capability.query/response,
  task.offer/accept/reject/progress/result/error/cancel) išlaikomi.
- Nauji kanoniniai tipai pridedami; seni tampa alias (žr.
  protocol/SPECIFICATION.md atitikties lentelę). Lūžtančių pakeitimų nėra.
- Žodynas ir gramatika nekeičiami.
- SDK API `validate()` / `make()` išlaikoma, pridedamos naujos klasės.

## Rizikos
- Tapatybė 1.0 deklaratyvi; parašai (HMAC pavyzdys SDK) neprivalomi.
- In-memory registry/bus yra reference implementation, ne produkcinis serveris.
- Mokėjimai tik specifikacija, reikalauja žmogaus patvirtinimo.
