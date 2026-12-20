# VELORA valdymas

VELORA ir VAP yra atviras, bendruomenės vystomas projektas.
**VAP nėra oficialiai pripažintas pramonės standartas** ir taip
nepozicionuojamas.

## Licencija
- Kodas ir specifikacija: MIT (žr. LICENSE).
- Žodyno duomenys iš DML6/CLARIN-LT: CC BY 4.0 (atribucija
  language/VELORA_CHANGELOG.md).

## Versijos
SemVer atskirai: kalba, žodynas, protokolas, SDK. Žr. VERSIONING.md.
Kalbos gramatika 1.0, žodynas 1.1, VAP 1.0.

## Taisyklių lygiai
- **[P] patvirtinta** — keičiama tik su pagrindimu ir changelog įrašu.
- **[S] siūloma** — galima keisti diskusijoje.

## Contribution
1. Issue arba PR su problema ir siūlomu pakeitimu.
2. Specifikacijos pakeitimai: atnaujinti schemą, SDK (abu), validatoriu,
   testus ir pavyzdžius kartu.
3. Testai privalo praeiti: `python3 -m unittest discover -s tests`,
   `python3 tests/interop_check.py`, `python3 validator/validate.py examples/*.json`.
4. Patvirtintų žodžių reikšmės nekeičiamos savavališkai.

## Change proposal procesas
Pasiūlymas → diskusija → suderinamumo patikrinimas → įgyvendinimas
su testais → changelog → versijos pakėlimas pagal VERSIONING.md.

## Backward compatibility
Alias tipai ir seni laukai palaikomi bent vieną MINOR ciklą.
Lūžtantys pakeitimai tik MAJOR versijoje su migracijos aprašu.

## Security disclosure
Saugumo spragas pranešti privačiai repo savininkui (GitHub security
advisory), ne viešame issue. Atskleidimas po pataisymo.

## Compliance
Implementacija laikoma VAP 1.0 suderinama, jei: praeina validatoriu,
palaiko 17 kanoninių tipų, task lifecycle būsenas, klaidų kodus ir
dviejų agentų scenarijų (examples/agent_scenario.*).
