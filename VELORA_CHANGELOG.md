# VELORA changelog

## 1.0 — 2026-12-20

### Auditas ir dublikatų taisymas (663 → 657 branduolys)
Pradinė versija išsaugota: VELORA_DICTIONARY_v0.9_original.md (nekeista).
Rasti 12 dublikatų; nė vienas unikalus žodis neprarastas:
- ji: ara → **anasa** (ara liko tik „jis").
- rasti: iva → **irama** (iva liko tik „matyti").
- kelias (kūno dalis): ena → **orona** (ena liko „kelias (gatvė)").
- vonia padalinta: elara vonia (kambarys), omaza vonia (indas).
- žuvis padalinta: esila žuvis, oliza žuvis (maistas).
- Pašalinti 6 pasikartojantys įrašai (liko po vieną): siena, stogas,
  grindys, langas, durys, vanduo. Todėl branduolys 663 − 6 = 657.

### Gramatika
- Sukurta pilna gramatika (VELORA_GRAMMAR.md): 18 temų + žodžių daryba,
  tarimas/rašyba, klaidų tikrinimo sąrašas. Patvirtintos taisyklės [P]
  atskirtos nuo pasiūlymų [S].
- Įteisinta: griežta SOV tvarka; daugiskaita -ma; posesyvas -va;
  linksniai tvarka ir prielinksniais (ni, si, ti, ri, mi, vu, zu, za, zo);
  klausiamieji be brūkšnelio (eona, iona, uona, aona, oona, lona, vana) —
  ankstyvas užrašymas e-ona pakeistas, pagrindimas: brūkšnelis paliekamas
  tik klitikams/sudurtiniams žodžiams/skaičiams.
- Veiksmažodis: -a/-i/-o/-u išlaikyta; pridėta -e bendratis/liepiamoji.
  -u pripažinta nuosaka, ne laiku; noras praeityje/ateityje per iluva.
- Skaičiai 6–9 įteisinti kaip pagrindiniai skaitvardžiai (ne aritmetika).
- Žodžio ilgis: 3–9 raidės (iki 10 simbolių); ilgis rodo lygį/dažnumą —
  branduolys 3–5, prioritetiniai 5–7, plėtra 7–9. Esami žodžiai dėl to nekeisti.

### Žodyno plėtra (+200 +10 000 = 10 857)
- **Prioritetiniai +200**: po 25 žodžius 8 srityse (statybos/remontas,
  verslas, technologijos, bendravimas, kasdienis gyvenimas, emocijos,
  kelionės, finansai), formos 5–7 raidžių.
- **Plėtra +10 000**: lietuviški žodžiai iš viešo ispell-lt rašybos žodyno
  (https://github.com/ispell-lt/ispell-lt, BSD-3-Clause; failai
  lietuviu.zodziai ir lietuviu.veiksmazodziai, veiksmažodžiai imti
  bendraties forma -ti/-tis). Iš ~10 759 tinkamų kandidatų (atmetus
  branduolį/prioritetinius, trumpesnius nei 3 raides ir neabėcėlinius)
  tolygiai per abėcėlę atrinkta 10 000. Kategorija priskirta automatiškai:
  veiksmažodžiai → i-, būdvardžiai (ispell žyma B) → u-, asmenų priesagos
  → a-, vietų priesagos → e-, likę → o-. Plėtros lygis nėra ranka
  patikrintas kiekvienas žodis; CSV stulpelis `lygis` tai aiškiai žymi.
  Formos 7–9 raidžių (kas penktas žodis 9 raidžių).
- Programiškai patikrinta: 10 857 įrašai, 0 dublikatų VELORA pusėje,
  0 dublikatų lietuvių pusėje, visos formos atitinka skiemenų taisyklę,
  ilgiai: 3 raidės — 34, 5 — 723, 7 — 8 100, 9 — 2 000.
  Kategorijos: a 642, e 305, i 1 270, o 5 776, u 2 864.

### Pavyzdžiai
VELORA_EXAMPLES.md: 100 LT→VELORA, 100 VELORA→LT, 30 klausiamųjų,
30 neigiamų, 30 būtojo/būsimojo laiko, 20 dialogų. Generuoti iš
branduolio/prioritetinių žodžių šablonais pagal gramatiką ir
programiškai patikrinti: 0 neegzistuojančių žodžių.

### Prieštaravimai / atviri klausimai
Žr. VELORA_GRAMMAR.md 21 skyrių. Svarbiausi: „privalau" raiška
(pa dalelytė tik pasiūlymas), mi dvi reikšmės, e-/u- subkategorijų
negriežtumas plėtros lygmenyje, FIXA šūkio liepiamoji forma
(Ive. Ise. Ire.) vs dabartinis Iva. Isa. Ira.

## 1.1 — 2026-12-20 (žodynas +100 000 dabartinės kalbos žodžių)

Jono pasirinkimas: „Pridėk 100 000 dabartinės kalbos žodžių".
Galutinis žodynas: **110 857 įrašai** (10 857 + 100 000). Esami
įrašai nepakeisti; originalas VELORA_DICTIONARY_v0.9_original.md
nepaliestas.

### Šaltiniai (bandyti keli, pasirinktas DML6)
- **Pasirinktas: DML6 / Dabartinės lietuvių kalbos žodynas, 6 leid.**
  Dadurkevičius, V. (2020). *Assessment Data of the Dictionary of
  Modern Lithuanian versus Joint Corpora*. Vilniaus universitetas,
  Vytauto Didžiojo universitetas. CLARIN-LT,
  http://hdl.handle.net/20.500.11821/36, licencija **CC BY 4.0**.
  Atsisiųsta kopija iš https://huggingface.co/datasets/andriusval/dml6-hunspell
  (failas original/DML6_vs_JCL.zip, originalas be pakeitimų).
  Naudoti failai: `DML6_lemmas_vs_JCL.txt` (85 893 eilutės: lemma,
  kalbos dalis, dažnumas Jungtiniame lietuvių kalbos tekstyne) ir
  `lt_LT_DML6.dic` (202 275 hunspell įrašai — eksplicitinės ir
  implicitinės DML6 lemmos) bei `JCL_types_vs_DML6.txt` dažnumui.
- ispell-lt / hunspell lt_LT (GitHub) — jau naudotas plėtrai;
  lietuviu.zodziai 10 235 + lietuviu.veiksmazodziai 5 636 eilučių,
  per mažas 100 000 tikslui be afiksų formų generavimo.
- Leipzig Corpora (lit_news_2019, 471 110 tipų) ir DLKT/BLKT
  dažnumo sąrašai (CC BY 4.0) — žodžių formos, ne lemmos; naudoti
  tik kaip atsarginis variantas, neprireikė, nes DML6 lemmų pakako.
  Afiksais generuotų formų (lygis=forma) neprireikė visai.

### Metodas
- **lemma +77 070**: visos DML6 lemmos, kurių dar nebuvo žodyne
  (≥2 raidės, tik lietuviška abėcėlė; tikriniai vardai palikti
  didžiąja raide kaip šaltinyje). Tai visos tinkamos lemmos iš
  85 893 eilučių — daugiau tikrų dabartinės kalbos lemmų šaltinyje
  nėra, todėl likutis papildytas implicitinėmis lemmomis.
- **lemma-impl +22 930**: lt_LT_DML6.dic įrašai, kurių nėra lemmų
  sąraše (kandidatų 115 679). Atranka: 10 718 su dažnumu tekstyne
  (mažėjančiai; didžiausias 163 212), likusios 12 212 tolygiai per
  abėcėlę iš 104 961 kandidato be dažnumo. Tai išvestiniai žodžiai
  (implicitinės lemmos), ne atskiros DLKŽ antraštės — atskiras lygis
  CSV tai aiškiai žymi. Jokių išgalvotų lietuviškų žodžių.
- Kategorija: pagal kalbos dalį (V→i, A/R→u, N pagal asmenų/vietų
  priesagas a-/e-, kitaip o-; tarnybiniai žodžiai o- sąvokos);
  lemma-impl — pagal priesagas (-ti/-tis i-, prieveiksmių -ai/-iai u-,
  asmenų a-, būdvardžių u-, vietų e-, kitaip o-). Automatiškai,
  kiekvienas žodis ranka netikrintas; pastabose kalbos dalis ir dažnumas.
- VELORA formos: unikalios, prefiksas pagal kategoriją, skiemenų
  taisyklė, galūnė -a, iki 10 simbolių. Dažniausios lemmos gavo
  likusias 7 raidžių formas (7 raidžių kombinacijų prefiksui tik
  12 800), kitos — 9 raidžių. Naujų formų ilgiai: 7 — 34 941,
  9 — 65 059.

### Patikrinimas (programiškai)
110 857 įrašai; lygiai: branduolys 657, prioritetiniai 200,
pletra 10 000, lemma 77 070, lemma-impl 22 930. 0 dublikatų VELORA
pusėje, 0 dublikatų lietuvių pusėje (raidžių registras neskiriamas),
0 formų, pažeidžiančių skiemenų taisyklę ar 10 simbolių ribą,
kategorijos prefiksas visur atitinka kategoriją. Ilgiai iš viso:
3 — 34, 5 — 723, 7 — 43 041, 9 — 67 059. Prefiksai: a 4 344,
e 736, i 38 160, o 51 467, u 16 150.

### Dokumentai
VELORA_DICTIONARY.csv — pilnas (110 857). VELORA_DICTIONARY.md —
branduolys+prioritetiniai+plėtra pilnai, lemma/lemma-impl tik
statistika su nuoroda į CSV (100 000 eilučių MD būtų neskaitomas).
VELORA_GRAMMAR.md ir VELORA_AI_SYSTEM_PROMPT.md — atnaujinti skaičiai.
Pavyzdžiai nekeisti. Trūkumas: tikrų DML6 lemmų užteko 77 070 iš
100 000; likę 22 930 yra implicitinės (išvestinės) lemmos, pažymėtos
atskiru lygiu — tai sąžiningas maksimumas be formų generavimo.

## Validacija — kalba 1.0 stabilu (2026-12-20)

Atlikta gramatikos validacija (detalės VELORA_VALIDATION.md):
programiškai patikrinti visi pavyzdžiai, veiksmažodžių formos
(-a/-i/-o/-u/-e: 0 susidūrimų), -ma (2 246 susidūrimai be
brūkšnelio) ir -va (2 245) susidūrimai visame žodyne, gramatikos,
žodyno ir AI prompt prieštaravimai.

Pataisymai (patvirtinti žodžiai nekeisti):
- Brūkšnys -ma/-va privalomas; analizės prioritetas apibrėžtas.
- Modalumas: pa + bendratis = privalau [P] (inata reiškia
  „saugoti", ankstyva konstrukcija buvo klaidinga).
- Palyginimas: me = mažiau [P] vietoj mi (mi lieka „su").
- ni tik vieta; ti kryptis/naudininkas pagal poziciją šablone.
- Deterministinis sakinio šablonas ir vertimo prioritetai
  (gramatikos 2 ir 23 sk.), kad du agentai verstų vienodai.
- Klausiamieji žodžiai įtraukti į norminį sąrašą; daugiskaita po
  skaičiaus >1 nevartojama; esamasis noras tik -u; ra tik „labai";
  sąlygos laikų taisyklė; metų užrašymas skaitmenimis.
- VELORA_EXAMPLES.md pergeneruotas (unikalūs, prasmingi,
  patikrinti sakiniai ir dialogai).
- Naujas VELORA_TESTS.md: 120 automatinių gramatikos testų.
- VELORA_AI_SYSTEM_PROMPT.md perrašytas pagal pataisytą gramatiką.
- Versijos: kalba (gramatika) 1.0 stabilu; žodyno leidimas 1.1
  (110 857 įrašai) — numeracija paaiškinta dokumentuose.
