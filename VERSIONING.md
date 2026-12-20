# Versijų politika

Semantinis versijavimas (SemVer) atskirai kiekvienam komponentui:
kalba, žodynas, VAP protokolas, SDK.

- **MAJOR** — lūžtantys pakeitimai (senas klientas nebesupranta).
- **MINOR** — nauji tipai/laukai, atgal suderinama.
- **PATCH** — pataisymai, dokumentacija.

## Protokolo suderinamumas
- Žinutėje `version` privaloma. Vykdytojas, gavęs nežinomą MAJOR,
  atsako klaida `unsupported_version`.
- Nežinomi laukai ignoruojami. Nežinomas `type` — klaida `invalid_input`.
- Alias tipai (capability.query ir kt.) palaikomi bent vieną MINOR ciklą
  po kanoninio tipo įvedimo ir pažymimi deprecated specifikacijoje.
- Agentas deklaruoja `protocol_versions` registracijoje; klientas
  renkasi aukščiausią bendrą versiją.
