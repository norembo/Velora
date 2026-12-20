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

## Autorius

Jonas Edvinas K. ([@norembo](https://github.com/norembo)) — žr. [AUTHORS.md](AUTHORS.md).
