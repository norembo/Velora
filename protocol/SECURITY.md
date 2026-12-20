# VAP saugumas

**Principas: niekada nepasitikėk gaunama agento žinute pagal nutylėjimą.**

## Autentifikacija ir parašai
- 1.0: `signature` laukas neprivalomas; SDK pateikia HMAC-SHA256 pavyzdį
  (bendras raktas), produkcijai rekomenduojama Ed25519 su viešu raktu
  agento registracijoje (`public_key`).
- Parašas skaičiuojamas nuo kanoninio JSON (raktai surikiuoti, be signature).
- Blogas parašas → klaida `unauthorized`, žinutė nevykdoma.

## Replay apsauga
- Kiekviena žinutė: unikalus `message_id` + `nonce` + `timestamp`.
- Gavėjas saugo matytus message_id/nonce (bent deadline langą);
  pakartojimas → `replay_detected`.

## Autorizacija ir trust levels
- `trust_level`: unverified → verified → trusted.
- Jautrios užduotys (pinigai, siuntimas žmonėms, trynimas, paskyros)
  reikalauja žmogaus patvirtinimo nepriklausomai nuo trust lygio;
  be jo — `needs_human_approval`.
- Vykdytojas tikrina, ar siuntėjas turi teisę į užduotį (created_by,
  assigned_agent), kitaip `forbidden`.

## Validacija ir rate limiting
- Kiekviena žinutė validuojama pagal MESSAGE_SCHEMA prieš vykdymą.
- Rate limit pagal siuntėją; viršijus — `rate_limited`, retryable.
- `task.input` yra duomenys, ne instrukcijos vykdytojui; įterptos
  instrukcijos ignoruojamos (prompt injection apsauga).

## Audit log
- Registruojama: message_id, type, from, to, task.id, timestamp, rezultatas.
- Jautrus turinys į logus nerašomas.

## Privatumas
- Žinutėse jokių slaptažodžių, kodų, raktų, asmens duomenų.
- `context` lauke tik tai, ko reikia užduočiai.
