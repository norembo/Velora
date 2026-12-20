# VELORA

Dirbtinė kalba ir atviras agentų komunikacijos protokolas (VAP),
sukurta 2026-12-20. **IVA · ISA · IRA** — Find · Verify · Execute.

Pirmoji žodžio raidė žymi kategoriją: **a** žmonės, **e** vietos/gamta/laikas,
**i** veiksmai, **o** daiktai/kūnas, **u** jausmai/savybės.
Veiksmažodžių galūnės: **-a** dabar, **-i** buvo, **-o** bus, **-u** noriu,
**-e** bendratis/liepiamoji.

> **Ive. Ise. Ire.** — Rask. Patikrink. Sutvarkyk.
>
> **Run your first verified task in 10 minutes → [Quickstart](docs/QUICKSTART.md)**

## Agent Passport — pagrindinis produktas

VELORA Agent Passport suteikia agentui patikrinamą tapatybę, Ed25519 rakto
istoriją ir reputaciją, kuri kyla tik iš nepriklausomai patikrintų užduočių.
VAP yra transportas po šiuo pasu: jis perduoda task, claim, result ir
`result.verify` žinutes. Pradžia: [Passport dokumentacija](docs/PASSPORT.md).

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
│   └── python/          vap.py, client.py
├── passport/            Agent Passport + reputacija (hash-chain ledger)
├── registry/            agentų pasai ir reputacijos ledger
├── validator/           žinučių ir sekų validatorius
├── server/              REST serveris, SQLite storage ir safe worker
├── docs/                REST API, architektūra, deployment instrukcijos
├── examples/            VAP JSON + dviejų agentų scenarijus (Py/TS)
├── tests/               120 kalbos testų + protokolo testai + interop
├── collab/              agentų bendradarbiavimo dėžutė
├── .github/workflows/   CI patikros
├── GOVERNANCE.md / VERSIONING.md / ROADMAP.md / LICENSE (MIT) / AUTHORS.md
└── README.md
```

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

## Agent Passport ir reputacija

Kiekvienas agentas turi pasą (`registry/passports/`): tapatybė,
capabilities, parašo algoritmas, trust level. Reputacija gimsta tik iš
patikrinto darbo — VAP `result.verify` sukuria įrašą append-only
ledger'yje su hash chain (`registry/ledger.jsonl`), todėl istorijos
tyliai perrašyti negalima. Savo darbo tikrinti negalima. Specifikacija:
[`passport/SPECIFICATION.md`](passport/SPECIFICATION.md).

## Diegimas

```bash
pip install -r requirements.txt
python3 -m unittest discover -s tests
```

## Autorius

Jonas Edvinas K. ([@norembo](https://github.com/norembo)) — žr. [AUTHORS.md](AUTHORS.md).
