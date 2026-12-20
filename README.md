# VELORA

Dirbtinė kalba ir agentų protokolas, sukurta 2026-12-20.
Pirmoji žodžio raidė žymi kategoriją: **a** žmonės, **e** vietos/gamta/laikas,
**i** veiksmai, **o** daiktai/kūnas, **u** jausmai/savybės.
Veiksmažodžių galūnės: **-a** dabar, **-i** buvo, **-o** bus, **-u** noriu,
**-e** bendratis/liepiamoji.

> **Ive. Ise. Ire.** — Rask. Patikrink. Sutvarkyk.

```
Velora/
├── language/            gramatika 1.0, žodynas 110 857 (leidimas 1.1)
│   └── dictionary-parts/  žodyno CSV, 5 dalys
├── protocol/            VAP 1.0
│   ├── SPECIFICATION.md
│   ├── MESSAGE_SCHEMA.json
│   ├── TASK_LIFECYCLE.md
│   └── SECURITY.md
├── sdk/
│   ├── typescript/      vap.ts
│   └── python/          vap.py
├── validator/           žinučių validatorius
├── examples/            VAP pavyzdžiai + sakinių pavyzdžiai
├── tests/               120 kalbos testų + VAP testai
├── GOVERNANCE.md
└── README.md
```

Žodyno šaltiniai: branduolys sukurtas kartu su kalba; plėtra iš ispell-lt ir
Dabartinės lietuvių kalbos žodyno (DML6) duomenų, CLARIN-LT, CC BY 4.0.
