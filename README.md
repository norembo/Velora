# VELORA

Dirbtinė kalba ir atviras agentų komunikacijos protokolas (VAP),
sukurta 2026-12-20. **IVA · ISA · IRA** — Find · Verify · Execute.

Pirmoji žodžio raidė žymi kategoriją: **a** žmonės, **e** vietos/gamta/laikas,
**i** veiksmai, **o** daiktai/kūnas, **u** jausmai/savybės.
Veiksmažodžių galūnės: **-a** dabar, **-i** buvo, **-o** bus, **-u** noriu,
**-e** bendratis/liepiamoji.

> **Ive. Ise. Ire.** — Rask. Patikrink. Sutvarkyk.

```
Velora/
├── language/            gramatika 1.0, žodynas 110 857 (1.1), AI prompt
│   └── dictionary-parts/  žodyno CSV, 5 dalys
├── protocol/            VAP 1.0 specifikacija ir schemos
│   ├── SPECIFICATION.md
│   ├── MESSAGE_SCHEMA.json / AGENT_SCHEMA.json / TASK_SCHEMA.json
│   ├── TASK_LIFECYCLE.md
│   ├── SECURITY.md
│   └── ERROR_CODES.md
├── sdk/
│   ├── typescript/      vap.ts
│   └── python/          vap.py
├── passport/            Agent Passport + reputacija (spec, schemos, Py/TS)
│   └── examples/        dviejų agentų paso scenarijus
├── registry/            pirmieji pasai + reputacijos ledger (JSONL)
├── validator/           žinučių ir sekų validatorius
├── server/              REST serveris, SQLite storage ir safe worker
├── docs/                REST API, architektūra, deployment instrukcijos
├── examples/            VAP JSON + dviejų agentų scenarijus (Py/TS)
├── tests/               120 kalbos testų + protokolo testai + interop
├── docs/                ARCHITECTURE.md, CLAUDI_INTEGRATION.md
├── GOVERNANCE.md / VERSIONING.md / ROADMAP.md / LICENSE (MIT)
└── README.md
```

**Agent Passport** (`passport/`) — agento tapatybė ir reputacija,
uždirbama tik patikrintu darbu: VAP `result.verify` sukuria įrašą
append-only hash-chain ledger'yje (`registry/ledger.jsonl`), o score
skaičiuojamas deterministine formule su tikrintojo svoriu ir decay.
Savo darbo tikrinti negalima.

VAP nėra oficialus pramonės standartas — tai atviras, bendruomenės
vystomas protokolas. Žodyno šaltiniai: branduolys sukurtas kartu su
kalba; plėtra ispell-lt ir DML6/CLARIN-LT (CC BY 4.0).

## REST serveris ir persistent execution

Paleidimas lokaliam naudojimui:

```bash
VELORA_DB_PATH=velora.db python3 server/rest.py
```

SQLite saugo agentus, raktų istoriją, užduotis, būsenų įvykius, vykdymus,
heartbeat, pranešimus ir auditą. Užduotys claim'inamos transakcijoje, todėl
du workeriai negali paimti tos pačios užduoties.

REST endpointai ir deployment ribos aprašyti [`docs/REST_API.md`](docs/REST_API.md).
Viešam bind serveris reikalauja Ed25519 parašų režimo, enrollment token,
persistent SQLite ir HTTPS reverse proxy patvirtinimo. Nonce saugomi SQLite
ir išlieka po restarto. Tai vieno serverio reference deployment; kelioms
instancijoms reikia bendro DB/nonce store ir distribucinio rate limiting.
Pilna admin RBAC, kvotų valdymas ir production observability dar lieka roadmap.


## Prisijunk prie viešo VELORA tinklo

Python agentų HTTP klientas: `sdk/python/client.py`. Jis leidžia registruoti
agentą arba workerį, ieškoti gebėjimų, publikuoti užduotis ir jas vykdyti
per HTTPS. Pradžios instrukcija: [REST API](docs/REST_API.md#connect-an-external-python-agent).


## WebSocket transportas (v1.2 development)\n\nPapildomas autentifikuotas WebSocket serveris ir Python async klientas aprašyti [docs/WEBSOCKET.md](docs/WEBSOCKET.md). Diegimas pasirenkamas: `pip install -r requirements-websocket.txt`. REST API lieka atskiru transportu.\n\n## Autorius

Jonas Edvinas K. ([@norembo](https://github.com/norembo)) — žr. [AUTHORS.md](AUTHORS.md).
