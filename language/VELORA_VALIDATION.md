# VELORA gramatikos validacija — klaidų sąrašas

Data: 2026-12-20. Tikrinta programiškai ir ranka: VELORA_GRAMMAR.md,
VELORA_DICTIONARY.csv (110 857 įrašai), VELORA_DICTIONARY.md,
VELORA_AI_SYSTEM_PROMPT.md, VELORA_EXAMPLES.md.
Rezultatas: stabili kalbos versija **1.0**, žodyno leidimas **1.1**
(žodynas plėstas, gramatika nekeista iš esmės — numeracija suderinta
gramatikos ir prompt pradžioje).

## Programinio patikrinimo rezultatai

- Žodynas: 110 857 įrašai, **0 dublikatų** VELORA pusėje,
  **0 dublikatų** lietuvių pusėje, visos formos pagal skiemenų
  taisyklę, ilgiai 3 (34), 5 (723), 7 (43 041), 9 (67 059).
- Veiksmažodžių formos: 38 160 i- žodžių; -i/-o/-u/-e formos
  **nesutampa su jokiu žodyno žodžiu** (0 susidūrimų kiekvienai
  galūnei) — formos atpažįstamos vienareikšmiškai.
- Daugiskaita -ma: **2 246 susidūrimai** be brūkšnelio
  (ala+ma = alama „jūs", ama+ma = amama „statybininkas" ir t.t.).
- Posesyvas -va: **2 245 susidūrimai** be brūkšnelio
  (ala+va = alava „vaikas", ama+va = amava „programuotojas").
  Mažybinė -la ir didinamoji -ra turėtų po 2 246 susidūrimus.
- Pagalbiniai žodžiai, skaičiai ir klausiamieji žodyne neegzistuoja
  (0 įrašų) — jie apibrėžti tik gramatikoje/prompt.
- Pavyzdžiai (prieš taisymą): 360 VELORA sakinių, tik 290 unikalių;
  skyriuose dubliavosi 40/100, 24/100 ir 10/30 sakinių; dialogų
  unikalių buvo 5 iš 20. Nežinomų žodžių 0, bet vertimai turėjo
  klaidų (žr. K2). Po taisymo: visi skyriai 100% unikalūs,
  nežinomų žodžių 0 (370 VELORA sakinių patikrinta).
- Testai: 120 testų VELORA_TESTS.md, nežinomų žodžių 0.

## Klaidos pagal sunkumą

### Kritinės (keičia reikšmę / laužo deterministinį vertimą)

- **K1. -ma/-va susidūrimai.** Be brūkšnelio daugiskaita ir posesyvas
  sutampa su kitais žodžiais (2 246 / 2 245 atvejai), įskaitant
  ala-ma (draugai) vs alama (jūs). Pataisymas [P]: brūkšnys
  privalomas, analizės prioritetas apibrėžtas (forma su brūkšneliu
  visada klitikas), šnekamojoje kalboje pauzė prieš klitiką.
  Patvirtinti žodžiai nekeisti. (Gramatika 4–5, 20, 23 sk.)
- **K2. Pavyzdžių vertimo klaidos.** Pvz. „Ata-va oliva ulema"
  išversta „Mano/tavo/jo mėsą yra mažas" (turi būti „Tėčio mėsa
  maža"); „Anasa ti elira iza" — „Ji miega į miške" (ti su statiniu
  veiksmažodžiu); „Ama nori taisyti" (asmuo); semantiškai
  beprasmiški deriniai („Tu miegi mėsą", „Jis valgo raktą") ir
  dubliavimasis. Pataisymas: VELORA_EXAMPLES.md pergeneruotas
  prasmingais deriniais, unikalus, programiškai patikrintas.
- **K3. „Privalau" konstrukcija klaidinga.** Gramatika siūlė inata,
  bet inata žodyne reiškia „saugoti". Pataisymas [P]: modalinė
  dalelytė **pa** + bendratis (Ama pa ire). pa nesutampa su jokiu
  esamu žodžiu. (15 sk.)
- **K4. Palyginimo mi dviprasmybė.** mi reiškė ir „su", ir „mažiau".
  Pataisymas [P]: įvesta **me** (mažiau), me-ra (mažiausias);
  mi lieka tik „su". (16 sk.)
- **K5. ni/ti reikšmių persidengimas.** ni buvo „į/viduje", ti
  „į/pas/kam" — kryptis turėjo du vertimus. Pataisymas [P]:
  ni tik vieta; ti kryptis/naudininkas skiriama pagal poziciją
  šablone. (2, 13 sk.)

### Vidutinės (neaiškumas dviem agentams)

- **V1. Klausiamieji žodžiai** (aona, eona...) nebuvo pagalbinių
  žodžių sąraše, nėra žodyne ir laužo skiemenų taisyklę (hiatas).
  Pataisymas [P]: atskira uždara klasė, norminis sąrašas gramatikoje
  ir prompt, tarimas a-o-na. (1 sk.)
- **V2. Naudininko pozicija** prieštaravo šablonui (ti grupė prieš
  papildinį pavyzdyje, po papildinio taisyklėje). Pataisymas:
  papildinys visada prieš naudininką; pavyzdys pakeistas. (2, 5 sk.)
- **V3. Daugiskaita po skaičiaus** buvo „nebūtina, bet leistina" —
  du agentai verstų skirtingai. Pataisymas [P]: po skaičiaus >1
  -ma nevartojama. (4 sk.)
- **V4. Esamojo noro dvi formos** (-u ir ire iluva). Pataisymas:
  esamasis noras tik -u; iluva tik praeičiai/ateičiai. (8 sk.)
- **V5. ra trys reikšmės** (labai / tas / tęstinis). Pataisymas:
  ra tik „labai" po būdvardžio; kitos reikšmės [S]/pašalintos. (3, 7 sk.)
- **V6. Sąlygos pavyzdys** turėjo rašybos klaidą („ima-o") ir
  neapibrėžtą laikų derinimą. Pataisymas: ka + -o/-o ateičiai,
  ka + -a/-a bendrajai sąlygai. (12 sk.)
- **V7. Metų užrašymas** le-lula-le-lula-lala aritmetiškai
  klaidingas. Pataisymas: skaitmenys atskirai + enura. (18 sk.)
- **V8. Prompt trūkumai:** nebuvo privalau konstrukcijos, žemesniojo
  palyginimo, lygių prioriteto lemma/lemma-impl, rašybos klaida
  „iluva-o", pavyzdys su senu šūkiu. Pataisymas: prompt perrašytas.
- **V9. Versijų numeracija:** gramatika „1.0", žodynas „1.1" be
  paaiškinimo. Pataisymas: kalba 1.0 stabilu, žodyno leidimas 1.1;
  paaiškinta abiejų dokumentų pradžioje.

### Smulkios

- **S1.** Skaičių taisyklė nepilna (nebuvo 40–90, 21–99 sudarymo).
  Papildyta. (17 sk.)
- **S2.** Kelintiniai -va, mažybinė -la, savybės -va — susidūrimai
  su posesyvu/žodynu; aiškiai pažymėti [S] nepatvirtinti. (17, 19 sk.)
- **S3.** Alternatyvus klausimas su sa („bet") — [S], 1.0 verčiama
  dviem sakiniais. (10 sk.)
- **S4.** FIXA šūkis: norminė liepiamoji Ive. Ise. Ire.; senas
  Iva. Isa. Ira. leistinas kaip šūkis. (11 sk.)
- **S5.** e-/u- subkategorijos plėtros/lemma lygiuose automatiškos,
  pavieniai priskyrimai gali būti netikslūs — dokumentuota kaip
  atviras klausimas, žodžiai nekeisti. (21 sk.)

## Kas pakeista dokumentuose

- **VELORA_GRAMMAR.md** — perrašyta: deterministinis sakinio
  šablonas (2 sk.), bendratis/liepiamoji/modalumas (11, 15 sk.),
  prielinksniai/kryptis (13 sk.), palyginimas su me (16 sk.),
  dviprasmybių prioritetai (23 sk.), [P]/[S] žymėjimas visur.
- **VELORA_AI_SYSTEM_PROMPT.md** — nauja versija pagal pataisytą
  gramatiką, su analizės/vertimo procedūromis ir savikontrole.
- **VELORA_EXAMPLES.md** — pergeneruota: 100+100+30+30+30 sakinių
  ir 20 dialogų, unikalūs, prasmingi, patikrinti.
- **VELORA_TESTS.md** — naujas: 120 automatinių testų
  (LT | VELORA | taisyklė), apima laikus, klausimus, neiginius,
  daugiskaitą, posesyvą, palyginimą, sąlygą, modalumą,
  prielinksnius, bendratį/liepiamąją.
- **VELORA_CHANGELOG.md** — pridėtas validacijos skyrius.
- Žodynas ir originalas nekeisti; nė vienas patvirtintas žodis
  nepakeistas. Nauji elementai: dalelytės pa ir me (pagalbiniai
  žodžiai, ne žodyno žodžiai) — pagrindimas K3/K4.
