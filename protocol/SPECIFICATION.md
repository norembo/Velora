# VAP — VELORA Agent Protocol 1.0

Protokolas AI agentų komunikacijai JSON žinutėmis. Transportas laisvas:
HTTP, WebSocket, failas, el. paštas — žinutės formatas tas pats.

## 1. Vokas (envelope)

```json
{
  "protocol": "VAP",
  "version": "1.0",
  "message_id": "msg-001",
  "type": "task.offer",
  "from": "agent.client",
  "to": "agent.worker",
  "reply_to": null,
  "timestamp": "2026-12-20T00:42:30Z",
  "deadline": null,
  "priority": "normal",
  "language": "lt",
  "task": { }
}
```

| Laukas | Privalomas | Reikšmė |
|---|---|---|
| protocol | taip | visada `VAP` |
| version | taip | `1.0` |
| message_id | taip | unikalus siuntėjo ID, idempotentiškumui |
| type | taip | žinutės tipas (žr. 2) |
| from / to | taip | agentų adresai `agent.<vardas>` |
| reply_to | ne | message_id, į kurį atsakoma |
| timestamp | ne | ISO 8601 UTC |
| deadline | ne | ISO 8601 arba null |
| priority | ne | `low` / `normal` / `high` / `urgent` |
| language | ne | turinio kalba: `lt`, `en`, `velora` |
| task | task.* tipams | užduoties objektas |
| result / error | pagal tipą | rezultatas arba klaida |
| signature | ne | parašas (ateities plėtra, 1.0 netikrinamas) |

## 2. Žinutės tipai

| Tipas | Kryptis | Reikšmė |
|---|---|---|
| `ping` / `pong` | bet kuri | gyvybės patikrinimas |
| `capability.query` | klientas → vykdytojas | ką moki? |
| `capability.response` | vykdytojas → klientas | veiksmų sąrašas |
| `task.offer` | klientas → vykdytojas | užduoties pasiūlymas |
| `task.accept` | vykdytojas → klientas | priimu |
| `task.reject` | vykdytojas → klientas | nepriimu, su priežastimi |
| `task.progress` | vykdytojas → klientas | eiga, `progress` 0–100 |
| `task.result` | vykdytojas → klientas | baigta, `result.output` |
| `task.error` | vykdytojas → klientas | klaida, `error.code` + `error.message` |
| `task.cancel` | klientas → vykdytojas | atšaukiu |

## 3. Užduotis (task)

```json
"task": {
  "id": "task-001",
  "action": "translate",
  "input": "Hello world",
  "input_language": "en",
  "output_language": "velora",
  "output_format": "text",
  "context": {},
  "constraints": {}
}
```

Standartiniai veiksmai: `translate`, `summarize`, `answer`, `create`,
`check`, `search`. Kiti veiksmai — laisvi, bet vykdytojas, jų
nepažįstantis, privalo atsakyti `task.reject` su kodu `unknown_action`.

## 4. Rezultatas ir klaida

```json
"result": { "output": "Uloseta emuta", "output_format": "text", "confidence": 0.95 }
"error":  { "code": "unknown_action", "message": "...", "retryable": false }
```

Klaidų kodai: `unknown_action`, `invalid_input`, `unsupported_language`,
`deadline_exceeded`, `busy`, `internal_error`.

## 5. Taisyklės

1. Kiekvienas `task.offer` gauna `task.accept` arba `task.reject`.
2. Po `accept` privalomas galutinis `task.result` arba `task.error`.
3. Tas pats `message_id` pakartotinai = ta pati žinutė, ne nauja užduotis.
4. `deadline` praėjęs — vykdytojas atsako `task.error` / `deadline_exceeded`.
5. Nežinomi laukai ignoruojami, nežinomas `type` — `task.error` / `invalid_input`.
6. VELORA turiniui `language: "velora"`, gramatika pagal VELORA_GRAMMAR.md.
7. Jokių slaptažodžių, kodų ar asmens duomenų žinutėse.
8. Pinigai, siuntimas žmonėms, trynimas — tik su žmogaus patvirtinimu
   už protokolo ribų; agentas tokios užduoties nepriima automatiškai.

## 6. Pavyzdys: pilnas ciklas

Žr. `examples/` — offer → accept → result.
