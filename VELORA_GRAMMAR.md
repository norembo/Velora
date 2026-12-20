# VELORA gramatika 1.0 (stabilu, validuota)

Pilna dirbtinės kalbos VELORA specifikacija. Sukurta 2026-12-20,
validuota 2026-12-20 (žr. VELORA_VALIDATION.md).
Žodynas: VELORA_DICTIONARY.csv / .md — **žodyno leidimas 1.1**
(110 857 įrašai: branduolys 657, prioritetiniai 200, plėtra 10 000,
lemma 77 070, lemma-impl 22 930). **Kalbos (gramatikos) versija yra
1.0**; žodyno leidimo numeris 1.1 reiškia tik žodyno plėtrą, ne
gramatikos pasikeitimą. Pavyzdžiai: VELORA_EXAMPLES.md,
testai: VELORA_TESTS.md.

Žymėjimas: **[P]** patvirtinta taisyklė (galioja 1.0),
**[S]** pasiūlymas (nepatvirtinta; naudoti tik pažymėjus).

## 0. Audito santrauka

- Branduolys 657 žodžiai: kategorijos ir garsų taisyklė 100%,
  dublikatų nėra (663→657, žr. CHANGELOG).
- Visas žodynas (110 857): 0 dublikatų abiejose pusėse, visos formos
  pagal skiemenų taisyklę, ilgiai 3/5/7/9 raidės.
- Validacijos metu rasti ir ištaisyti prieštaravimai išvardyti
  VELORA_VALIDATION.md. Svarbiausi: -ma/-va susidūrimai (4–5 sk.),
  klausiamieji žodžiai (6 sk.), „privalau" raiška (15 sk.),
  palyginimo mi dviprasmybė (16 sk.), ni/ti reikšmės (13 sk.).

## 1. Žodžio sandara, ilgis, pagalbiniai žodžiai [P]

- Turinio žodis: kategorijos balsis + (priebalsis + balsis) skiemenys,
  baigiasi -a. Priebalsiai: l m n r s t v z. Balsiai: a e i o u.
- Kategorijos: **a-** žmonės, **e-** vietos/gamta/laikas,
  **i-** veiksmai, **o-** daiktai/kūnas/sąvokos, **u-** jausmai/savybės.
- **Ilgis 3–9 raidės (iki 10 simbolių):** 3, 5, 7 arba 9.
  Ilgis rodo lygį/dažnumą: branduolys 3–5, prioritetiniai 5–7,
  plėtra/lemma 7–9.
- **Pagalbiniai žodžiai** — uždara priebalsiu prasidedanti klasė
  (jų nėra žodyne; šis sąrašas yra pilnas ir norminis):
  na (ar), ze (ne), va (taip), ma (ir), ra (labai), sa (bet),
  ta (nes / negu palyginime), ka (jei), pa (privalau — modalinė
  dalelytė, 15 sk.), ni (viduje, vieta), si (ant), ti (į / kam),
  ri (iš, nuo), mi (su), vu (prie), zu (po), za (už), zo (prieš),
  mo (labiau), me (mažiau).
- **Skaičiai** — taip pat priebalsiniai: la 1, le 2, li 3, lo 4, lu 5,
  lala 6, lela 7, lila 8, lola 9, lula 10 (17 sk.).
- **Klausiamieji žodžiai** — atskira uždara klasė, vienintelė
  balsių sandūros (hiato) išimtis: aona kas, oona ką, eona kur,
  iona kada, uona kodėl, lona kiek, vana kaip. Tariami trimis
  skiemenimis: a-o-na, e-o-na ir t.t. Jų nėra žodyne; šis sąrašas
  yra norminis (validacijos pataisymas: anksčiau jie nebuvo
  įtraukti į pagalbinių žodžių sąrašą).

## 2. Sakinio tvarka — deterministinis šablonas [P]

Kad du agentai tą patį sakinį verstų vienodai, tvarka yra griežtas
šablonas su numeruotomis pozicijomis. Praleidžiamos tik tuščios
pozicijos; pozicijų eiliškumas niekada nekeičiamas.

```
[na / klausiamasis] [ka sąlyga,] VEIKSNYS [papildinys]
[naudininkas ti + X] [vietos/krypties grupė] [laiko aplinkybė]
[ze] [pa] [bendratis -e] VEIKSMAŽODIS
```

1. **Veiksnys** pirmas (išskyrus liepiamąją, 11 sk.).
2. **Papildinys** iškart po veiksnio. Ama ana ula. — Aš tave myliu.
   Ana ama ula. — Tu mane myli. Tvarka yra vienintelis skirtumas.
3. **Naudininkas** (ti + daiktavardis) po papildinio:
   Ama oma ti ala ila. — Duodu pinigų draugui.
   (Pastaba: ankstyvas užrašymas „Ama ti ala oma ila" 1.0 validacijoje
   pakeistas į šią tvarką — papildinys visada prieš naudininką.)
4. **Vietos/krypties grupė** (prielinksnis + daiktavardis) po
   papildinio/naudininko: Ama ora ni ema ira. — Dirbu darbą namuose.
5. **Laiko aplinkybė** prieš veiksmažodį: Ama erama iro. — Rytoj dirbsiu.
6. **ze** (neiginys) ir **pa** (privalau) — iškart prieš
   veiksmažodį/bendratį, tvarka ze prieš pa: Ama ze pa ire. — Neprivalau dirbti [S: neiginio aprėptis].
7. **Bendratis** (-e) prieš modalinį veiksmažodį (15 sk.):
   Ama ire iluza. — Galiu dirbti.
8. **Veiksmažodis visada paskutinis** (išskyrus jungtukais jungiamus
   sakinius, kur kiekvienas sakinys laikosi šablono).
- Būdvardis po daiktavardžio: ala ulava — geras draugas.
- Skaičius prieš daiktavardį: li ala — trys draugai.
- Jausmo/būdvardžio predikatas be jungties: Ama uma. — Aš džiaugiuosi.
  Ema ulela. — Namas didelis.

## 3. Daiktavardžiai [P]

- Giminė nekaitoma; jei svarbu — atskiri žodyno žodžiai
  (ala draugas, alara draugė).
- Artikelių nėra. [S] ra po daiktavardžio kaip „tas konkretus"
  **nenaudojama 1.0** (ra reiškia tik „labai" po būdvardžio/prieveiksmio;
  validacijoje pašalinta dviprasmybė).

## 4. Vienaskaita ir daugiskaita [P]

- Vienaskaita: pagrindinė forma (ala).
- Daugiskaita: forma + klitikas **-ma**, **visada su brūkšneliu**:
  ala-ma draugai, ema-ma namai (keli).
- **Susidūrimai (validacijos radinys):** be brūkšnelio ala+ma = alama
  (jūs), ala+va = alava (vaikas). Visame žodyne 2 246 žodžiai su -ma
  ir 2 245 su -va sutampa su kitu žodyno žodžiu, todėl **brūkšnys
  rašytinėje kalboje privalomas** ir yra vienintelis skiriamasis
  ženklas. Analizės prioritetas: forma su brūkšneliu visada skaitoma
  kaip klitikas; forma be brūkšnelio visada yra žodyno žodis.
  Šnekamojoje kalboje klitikas nekirčiuojamas ir tariamas su trumpa
  pauze; likusi dviprasmybė sprendžiama iš konteksto (žr. 23 sk.).
- Po skaičiaus, didesnio už 1, daugiskaita **nevartojama**
  (deterministinė taisyklė; anksčiau buvo „nebūtina, bet leistina"):
  li ala — trys draugai, ne *li ala-ma.
- Įvardžių daugiskaita yra atskiri žodžiai (alala, alama, alana);
  *ama-ma, *ana-ma nevartojami.
- Veiksmažodis su daugiskaita nesiderina.

## 5. Linksniai [P]

Linksnių galūnių nėra; santykiai — tvarka ir prielinksniais:
- Vardininkas: veiksnio pozicija. Ala ima. — Draugas eina.
- Galininkas: papildinio pozicija. Ama ala iva. — Matau draugą.
- Kilmininkas/posesyvas: **-va** po savininko, prieš daiktą,
  visada su brūkšneliu: ama-va ema — mano namai; ala-va osa — draugo
  automobilis. Susidūrimų taisyklė ta pati kaip -ma (4 sk.).
  Eiliškumas: savininkas-va + daiktas (+ būdvardis):
  ama-va ema ulema — mano maži namai. Daugiskaitos savininkas:
  ala-ma-va ema — draugų namai (pirmiausia -ma, tada -va).
- Naudininkas: ti + daiktavardis (pozicija po papildinio, 2 sk.).
- Vietininkas: ni + vieta (tik vieta, ne kryptis; 13 sk.).
- Įnagininkas: mi + įrankis/asmuo: mi ova — su įrankiu, mi ala — su draugu.
- Šauksmininkas: daiktavardis pradžioje su kableliu: Ala, ana ima?

## 6. Įvardžiai [P]

ama aš · ana tu · ara jis · anasa ji · alala mes · alama jūs · alana jie.
Posesyviniai: ama-va mano · ana-va tavo · ara-va jo · anasa-va jos ·
alala-va mūsų · alama-va jūsų · alana-va jų.
Klausiamieji: aona kas · oona ką · eona kur · iona kada · uona kodėl ·
lona kiek · vana kaip (1 sk.; be brūkšnelio).
[S] Sangrąžinis ir santykinis įvardžiai 1.0 neapibrėžti — verčiant
naudoti aprašomąją konstrukciją ir žymėti [?].

## 7. Būdvardžiai [P]

- Po daiktavardžio, nesiderina: ema ulela didelis namas,
  ema-ma ulela dideli namai.
- Predikatas be jungties: Ema ulela. — Namas didelis.
- Stiprinimas: ra po būdvardžio: ulava ra — labai geras.
  ra nevartojama po daiktavardžio (3 sk.) ir po veiksmažodžio
  (tęstinumo reikšmė pašalinta validacijoje; [S] ateičiai).

## 8. Veiksmažodžiai: laikai ir nuosakos [P]

Nekaitomas asmeniu. Keičiama tik paskutinė raidė. Visos penkios
formos programiškai patikrintos visam žodynui (38 160 i- žodžių):
nė viena -i/-o/-u/-e forma nesutampa su kitu žodyno žodžiu
(žodyno žodžiai baigiasi -a), todėl formos atpažįstamos vienareikšmiškai.

- **-a** esamasis: ima einu/eini/eina/einame/einate/eina
- **-i** būtasis: imi ėjau/ėjai/ėjo/ėjome/ėjote/ėjo
- **-o** būsimasis: imo eisiu/eisi/eis/eisime/eisite/eis
- **-u** geidžiamoji nuosaka (noriu atlikti; ne laikas): imu noriu eiti
- **-e** bendratis ir liepiamoji (skiriama pagal 11 sk. taisykles): ime eiti

Paradigma (ira dirbti):
| Lietuviškai | VELORA |
|---|---|
| Aš dirbu | Ama ira. |
| Tu dirbai | Ana iri. |
| Jis dirbs | Ara iro. |
| Mes norime dirbti | Alala iru. |
| Aš nedirbu | Ama ze ira. |
| Ar tu dirbi? | Na ana ira? |
| Aš galiu dirbti | Ama ire iluza. |
| Aš privalau dirbti | Ama pa ire. |

Noras praeityje/ateityje: bendratis + iluva su laiko galūne:
Ama ire iluvi. — Norėjau dirbti. Ama ire iluvo. — Norėsiu dirbti.
Esamasis noras verčiamas tik -u forma (deterministiškai; konstrukcija
ire iluva esamajam laikui nevartojama, kad du agentai verstų vienodai).

## 9. Neiginys [P]

**ze** iškart prieš veiksmažodį/bendratį/pa: Ama ze ira. — Nedirbu.
Ama ze iru. — Nenoriu dirbti. Ze ime! — Neik!
Dvigubas neiginys nevartojamas. Atsakymas „ne" vienas: Ze.
[S] „niekas/niekada": ze aona / ze iona — nepatvirtinta.

## 10. Klausimai [P]

- Taip/ne: **na** sakinio pradžioje, tvarka nesikeičia:
  Na ana ira? — Ar tu dirbi? Atsakymai: Va. / Ze.
- Klausiamasis žodis pradžioje, likusi tvarka pagal šabloną:
  Eona ana ima? — Kur eini? Iona ana iro? — Kada dirbsi?
  Uona ana ze ira? — Kodėl nedirbi? Oona ana ileta? — Ką perki?
- Alternatyvus klausimas [S]: sa tarp variantų — nepatvirtinta,
  nes sa reiškia „bet"; 1.0 verčiama dviem sakiniais.

## 11. Bendratis ir liepiamoji nuosaka [P]

- **Bendratis** -e vartojama: (a) po modalinių veiksmažodžių iluza/
  iluva (Ama ire iluza), (b) po pa (Ama pa ire), (c) kaip veiksmo
  pavadinimas sakinio papildinio pozicijoje [S].
- **Liepiamoji** -e: veiksnys praleidžiamas, sakinys baigiasi
  šauktuku, papildinys/vieta prieš veiksmažodį:
  Ema ime! — Eik namo! Ora ire! — Dirbk darbą! Ze ime! — Neik!
- **Mandagi liepiamoji:** veiksnys ana/alama + -e + taškas:
  Ana ema ime. — Prašom eiti namo.
- Skiriamasis testas (deterministinis): -e forma sakinio gale be
  veiksnio ir su „!" = liepiamoji; -e forma prieš modalinį
  veiksmažodį arba po pa = bendratis; ana/alama + -e + „." =
  mandagi liepiamoji. Kitais atvejais -e forma netaisyklinga.
- FIXA šūkis liepiamąja forma: **Ive. Ise. Ire.** (Rask. Patikrink.
  Sutvarkyk.) Ankstyvas „Iva. Isa. Ira." yra esamasis laikas be
  veiksnio — kaip šūkis leistinas, bet norminė forma yra Ive/Ise/Ire.

## 12. Sąlygos sakiniai [P]

**ka** sąlygos sakinio pradžioje; abu sakiniai laikosi šablono;
pagrindinis sakinys su -o, sąlygos sakinys su -o (ateities sąlyga)
arba -a (bendroji sąlyga):
Ka ana imo, ama imo. — Jei tu eisi, aš eisiu.
Ka ana ima, ama ima. — Jei tu eini, aš einu.
(Validacijos pataisymas: anksčiau pavyzdyje buvo rašybos klaida
„ima-o" ir mišri laiko vartosena be taisyklės.)
[S] Nerealioji sąlyga 1.0 neapibrėžta.

## 13. Prielinksniai, kryptis ir vieta [P]

Deterministinės reikšmės (validacijoje susiaurintos, kad nebūtų
dviejų vertimų):
- **ni** = tik vieta (viduje, prie vietos): ni ema — namuose.
  Kryptis su ni nevartojama.
- **ti** = kryptis (į, pas) ir naudininkas (kam). Skiriama pagal
  poziciją: ti grupė papildinio pozicijoje po papildinio =
  naudininkas; ti grupė vietos pozicijoje su judėjimo veiksmažodžiu
  (ima eiti ir pan.) = kryptis. Ama ti era ima. — Einu į miestą.
  Ama oma ti ala ila. — Duodu pinigų draugui.
- **ri** = iš, nuo: ri ema — iš namų.
- **si** = ant: si olala — ant stalo. **zu** = po: zu olala — po stalu.
- **vu** = prie, šalia: vu ela — prie jūros.
- **za** = už: za ema — už namo. **zo** = prieš: zo ema — prieš namą.
- **mi** = su (įnagininkas/bendrakeleivis): mi ala — su draugu.
  Palyginimo reikšmės mi nebeturi (16 sk.).
- Kryptis be prielinksnio leistina tik su ema (namo) ir eva/era
  tipo vietovardžiais po judėjimo veiksmažodžio papildinio
  pozicijoje: Ama ema ima. — Einu namo. Kitais atvejais ti privalomas.
- Prielinksninė grupė eina vietos pozicijoje (2 sk. šablonas).

## 14. Jungtukai [P]

ma ir · sa bet · ta nes · ka jei.
Ala ma ava ima. — Draugas ir meistras eina.
Ama ze ima, ta ama una. — Aš neinu, nes esu pavargęs.
[S] zo-ta (todėl), ma-ta (taip pat) — nepatvirtinta; 1.0 verčiama
aprašomai. Pastaba: ma kaip jungtukas rašomas atskirai, -ma kaip
daugiskaitos klitikas — su brūkšneliu; tai vienintelis skirtumas.

## 15. Modalumas [P]

Deterministinės konstrukcijos (kiekvienai reikšmei viena forma):
- **Noriu** (esamasis): veiksmažodis -u. Ama iru. — Noriu dirbti.
- **Norėjau / norėsiu:** bendratis + iluvi / iluvo (8 sk.).
- **Galiu / gali / gali...:** bendratis + iluza su laiko galūne:
  Ama ire iluza. — Galiu dirbti. Ama ire iluzi. — Galėjau dirbti.
  Ama ire iluzo. — Galėsiu dirbti.
- **Privalau:** **pa** + bendratis: Ama pa ire. — Privalau dirbti.
  (Validacijoje pa patvirtinta [P]: ankstyva konstrukcija su inata
  buvo klaidinga, nes inata žodyne reiškia „saugoti", ne „privalėti".
  pa nesutampa su jokiu žodyno žodžiu ar pagalbiniu žodžiu.)
- **Leidimas:** Na + bendratis + iluza?: Na ama ime iluza? — Ar galiu eiti?
- Neiginys prieš pa/bendratį: Ama ze pa ire. — Neprivalau dirbti.
  Ama ire ze iluza netaisyklinga (ze eina prieš bendratį:
  Ama ze ire iluza. — Negaliu dirbti.)

## 16. Palyginimai [P]

- Aukštesnysis: **mo** prieš būdvardį, **ta** prieš lyginamąjį objektą:
  Ema mo ulela ta elala. — Namas didesnis už butą.
- Žemesnysis: **me** prieš būdvardį, ta prieš objektą:
  Elala me ulela ta ema. — Butas mažesnis už namą.
  (Validacijos pataisymas: anksčiau žemesniajam vartota mi, kuri
  reiškia „su" — dviprasmybė pašalinta įvedus me. me nesutampa su
  jokiu esamu žodžiu.)
- Aukščiausiasis: **mo-ra**; žemiausiasis: **me-ra**:
  Ema mo-ra ulela. — Didžiausias namas.
- Palyginimas be objekto: mo/me + būdvardis predikate:
  Ema mo ulela. — Namas didesnis.
- [S] Lygybė (toks pat): neapibrėžta 1.0.

## 17. Skaičiai ir kiekis [P]

la 1 · le 2 · li 3 · lo 4 · lu 5 · lala 6 · lela 7 · lila 8 · lola 9 ·
lula 10 · lula-la 11 · lula-le 12 · le-lula 20 · li-lula 30 ·
lo-lula 40 · lu-lula 50 · lala-lula 60 · lela-lula 70 · lila-lula 80 ·
lola-lula 90 · lula-lula 100 · le-lula-lula 200 ·
lula-lula-lula 1000.
Taisyklė: dešimtys = vienetas + -lula; 11–19 = lula- + vienetas;
21–99 = dešimtis + - + vienetas (le-lula-la 21). Šimtai/tūkstančiai
analogiskai. Skaičius prieš daiktavardį; po skaičiaus >1
daugiskaitos -ma nevartojama (4 sk.): li ala, lula oma.
Kelintiniai [S]: skaičius + -va (la-va pirmas) — **nepatvirtinta**,
nes -va yra posesyvas; 1.0 kelintiniai verčiami aprašomai arba
skaičiumi su kontekstu.
Kiekis: ra po daiktavardžio = daug (oma ra — daug pinigų) [P];
lona kiek (klausiamasis).

## 18. Laikas ir data [P]

- enota rytas · enoza vidurdienis · enova vakaras · enosa naktis ·
  erola valanda · eroma minutė · erona sekundė.
- Laikrodis: skaičius + erola: li erola — 3 valanda.
  Minutės: li erola lu-lula eroma — 3:50 [S užrašymas].
- Savaitės dienos/mėnesiai žodyne (erata pirmadienis ... eriza gruodis).
- Data: diena (skaičius) + mėnuo: lula erina — liepos 10 d.
- Metai: skaitmenys atskirai + enura: le la le lala enura — 2026 metai.
  (Validacijos pataisymas: ankstyvas užrašymas le-lula-le-lula-lala
  buvo aritmetiškai klaidingas.)
- Laiko aplinkybė laiko pozicijoje (2 sk.): Ama erama iro.

## 19. Žodžių daryba [P]/[S]

- Profesija: ava + sritis: ava onina — gipso meistras. [P]
  Jei žodyne yra atskiras profesijos žodis (amala santechnikas),
  pirmenybė žodyno žodžiui (deterministinis prioritetas, 23 sk.).
- Sudurtiniai žodžiai: du turinio žodžiai su brūkšneliu, pagrindinis
  antras: ema-ova — namų įrankis. [P]
- Veiksmo pavadinimas i- → o- ta pačia šaknimi (ira → ora): tik
  esami žodyno žodžiai; naujų taip kurti negalima be žodyno
  patikrinimo. [S kaip produktyvi taisyklė]
- Mažybinė -la / didinamoji -ra: **[S] nepatvirtinta** — susidūrimai
  su žodyno žodžiais tokie patys kaip -ma/-va (2 246 atvejai);
  1.0 nevartojama.
- Savybės -va: **[S] nepatvirtinta** (posesyvo dviprasmybė).
- Naujas žodis: tik patikrinus CSV, kad forma laisva, pagal
  kategorijos/ilgio taisykles; žymėti [naujadarą], kol neįtrauktas.

## 20. Tarimas ir rašyba [P]

- Raidės kaip lietuvių: a e i o u, l m n r s t v z.
- Kirtis pirmame skiemenyje: Á-ma, É-va. Klitikų (-ma, -va)
  nekirčiuojama; šnekamojoje kalboje prieš klitiką daroma trumpa
  pauzė, kad ala-ma (draugai) skirtųsi nuo alama (jūs).
- Dvigarsių nėra; kiekvienas balsis atskiras skiemuo.
  Išimtis: klausiamieji aona/eona/... tariami su hiatu (a-o-na).
- Brūkšnelis tik: klitikams (-ma, -va), sudurtiniams žodžiams,
  sudėtiniams skaičiams, mo-ra/me-ra. Kitur nerašomas ir yra
  privalomas ten, kur nurodyta.
- Didžioji raidė: sakinio pradžia, tikriniai vardai.
- Svetimvardžiai perrašomi pagal tarimą išlaikant skiemenų taisyklę:
  Jonas → Ionasa [S]. Jei forma sutampa su žodyno žodžiu, rašoma
  didžiąja raide.

## 21. Prieštaravimai ir atviri klausimai (po validacijos)

Išspręsta validacijoje: pa (privalau) patvirtinta; me (mažiau)
įvesta vietoj mi; ni tik vieta, ti kryptis/naudininkas pagal
poziciją; klausiamieji įtraukti į norminį sąrašą; skaičiaus +
daugiskaitos taisyklė deterministinė; metų užrašymas pataisytas;
ra reikšmė susiaurinta iki „labai".
Lieka atvira [S]: kelintiniai, mažybinės formos, lygybės
palyginimas, nerealioji sąlyga, sangrąžinis/santykinis įvardžiai,
e-/u- subkategorijų griežtumas plėtros/lemma lygiuose (kategorija
ten priskirta automatiškai), šnekamosios kalbos -ma/-va dviprasmybė
be pauzės.

## 22. Klaidų atpažinimas [P]

Sakinys netaisyklingas, jei: pažeistas 2 sk. šablonas; turinio
žodis prasideda priebalsiu ir nėra pagalbinių/skaičių/klausiamųjų
sąraše; žodis >9 raidžių arba baigiasi ne -a (išskyrus veiksmažodžių
-i/-o/-u/-e); -ma/-va be brūkšnelio; daugiskaita po skaičiaus >1;
būdvardis prieš daiktavardį; skaičius po daiktavardžio; ze ne prieš
veiksmažodį/bendratį/pa; na ne pradžioje; ni su krypties reikšme;
mi palyginimo reikšme; žodžio nėra žodyne ir jis nesudarytas pagal
19 sk.; -e forma ne pagal 11 sk. testą.

## 23. Deterministinis vertimas ir dviprasmybių prioritetai [P]

Kad du nepriklausomi agentai verstų vienodai, galioja ši tvarka:
1. **Žodyno prioritetas:** branduolys > prioritetiniai > plėtra >
   lemma > lemma-impl. Jei lietuviškas žodis turi kelis atitikmenis,
   imamas aukščiausio lygio; jei tame pačiame lygyje keli — trumpesnis
   VELORA žodis; jei ir tai lygu — abėcėliškai pirmas.
2. **Formos analizės prioritetas:** (a) pagalbinis/skaičius/
   klausiamasis sąrašas; (b) forma su brūkšneliu = klitikas
   (-ma daugiskaita, -va posesyvas, mo-ra/me-ra); (c) -i/-o/-u/-e
   galūnė = veiksmažodžio forma iš -a bazės; (d) žodyno žodis;
   (e) sudurtinis žodis su brūkšneliu; (f) nežinomas — žymėti [?],
   neišgalvoti.
3. **Konstrukcijų prioritetas:** kiekvienai lietuviškai reikšmei
   viena konstrukcija pagal 8/11/15/16 sk. (noriu = -u, galiu =
   bendratis+iluza, privalau = pa+bendratis, daugiau = mo, mažiau = me).
4. **Tvarka** visada pagal 2 sk. šabloną; jokių laisvų perkėlimų.
5. Jei lietuviško žodžio žodyne nėra: sudurtinis žodis arba
   aprašymas esamais žodžiais + žyma [naujadarą]. Niekada nepateikti
   išgalvoto žodžio kaip patvirtinto.
6. [S] taisyklės verčiant nenaudojamos; jei be jų neįmanoma,
   rezultatas žymimas [S].
