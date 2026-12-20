# VELORA gramatikos testai 1.0

Automatiniai testai: lietuviškas sakinys, teisingas VELORA vertimas ir tikrinama taisyklė. Agentas, verčiantis pagal VELORA_GRAMMAR.md ir VELORA_AI_SYSTEM_PROMPT.md, turi gauti lygiai šias VELORA formas (deterministinis vertimas). Testų VELORA pusė programiškai patikrinta pagal žodyną ir išvestinių formų taisykles.

Iš viso testų: 120.

| # | Lietuviškai | VELORA | Taisyklė |
|---|---|---|---|
| 1 | Aš dirbu darbą. | Ama ora ira. | SOV, esamasis -a |
| 2 | Tu dirbi darbą namuose. | Ana ora ni ema ira. | SOV, esamasis -a |
| 3 | Jis dirba darbą namuose. | Ara ora ni ema ira. | SOV, esamasis -a |
| 4 | Ji dirba darbą. | Anasa ora ira. | SOV, esamasis -a |
| 5 | Mes dirbame darbą namuose. | Alala ora ni ema ira. | SOV, esamasis -a |
| 6 | Jūs dirbate darbą Palangoje. | Alama ora ni eva ira. | SOV, esamasis -a |
| 7 | Jie dirba darbą. | Alana ora ira. | SOV, esamasis -a |
| 8 | Draugas dirba darbą Palangoje. | Ala ora ni eva ira. | SOV, esamasis -a |
| 9 | Meistras dirba darbą Palangoje. | Ava ora ni eva ira. | SOV, esamasis -a |
| 10 | Mama dirba darbą. | Asa ora ira. | SOV, esamasis -a |
| 11 | Tėtis dirba darbą mieste. | Ata ora ni era ira. | SOV, esamasis -a |
| 12 | Kaimynas dirba darbą mieste. | Amara ora ni era ira. | SOV, esamasis -a |
| 13 | Aš valgau maistą. | Ama ola ita. | SOV, esamasis -a |
| 14 | Tu valgai duoną mieste. | Ana olila ni era ita. | SOV, esamasis -a |
| 15 | Jis valgo obuolį mieste. | Ara olola ni era ita. | SOV, esamasis -a |
| 16 | Ji valgo maistą. | Anasa ola ita. | SOV, esamasis -a |
| 17 | Mes valgome duoną sode. | Alala olila ni elena ita. | SOV, esamasis -a |
| 18 | Jūs valgote obuolį sode. | Alama olola ni elena ita. | SOV, esamasis -a |
| 19 | Jie valgo maistą. | Alana ola ita. | SOV, esamasis -a |
| 20 | Draugas valgo duoną sode. | Ala olila ni elena ita. | SOV, esamasis -a |
| 21 | Aš dirbau darbą. | Ama ora iri. | būtasis -i |
| 22 | Aš dirbsiu darbą. | Ama ora iro. | būsimasis -o |
| 23 | Aš valgiau maistą. | Ama ola iti. | būtasis -i |
| 24 | Aš valgysiu maistą. | Ama ola ito. | būsimasis -o |
| 25 | Aš gėriau kavą. | Ama olina iloni. | būtasis -i |
| 26 | Aš gersiu kavą. | Ama olina ilono. | būsimasis -o |
| 27 | Aš skaičiau knygą. | Ama olema ilemi. | būtasis -i |
| 28 | Aš skaitysiu knygą. | Ama olema ilemo. | būsimasis -o |
| 29 | Aš rašiau knygą. | Ama olema ileli. | būtasis -i |
| 30 | Aš rašysiu knygą. | Ama olema ilelo. | būsimasis -o |
| 31 | Aš mačiau jūrą. | Ama ela ivi. | būtasis -i |
| 32 | Aš matysiu jūrą. | Ama ela ivo. | būsimasis -o |
| 33 | Aš pirkau automobilį. | Ama osa ileti. | būtasis -i |
| 34 | Aš pirksiu automobilį. | Ama osa ileto. | būsimasis -o |
| 35 | Aš taisiau telefoną. | Ama ona iliti. | būtasis -i |
| 36 | Aš taisysiu telefoną. | Ama ona ilito. | būsimasis -o |
| 37 | Aš stačiau namus. | Ama ema ilivi. | būtasis -i |
| 38 | Aš statysiu namus. | Ama ema ilivo. | būsimasis -o |
| 39 | Aš gaminau maistą. | Ama ola ilomi. | būtasis -i |
| 40 | Aš gaminsiu maistą. | Ama ola ilomo. | būsimasis -o |
| 41 | Ar jie dirba darbą namuose. | Na alana ora ni ema ira? | klausimas na / klausiamasis žodis |
| 42 | Ar meistras dirba darbą. | Na ava ora ira? | klausimas na / klausiamasis žodis |
| 43 | Ar tėtis dirba darbą Palangoje. | Na ata ora ni eva ira? | klausimas na / klausiamasis žodis |
| 44 | Ar aš valgau duoną Palangoje. | Na ama olila ni eva ita? | klausimas na / klausiamasis žodis |
| 45 | Ar jis valgo maistą. | Na ara ola ita? | klausimas na / klausiamasis žodis |
| 46 | Ar mes valgome obuolį mieste. | Na alala olola ni era ita? | klausimas na / klausiamasis žodis |
| 47 | Ar jie valgo duoną mieste. | Na alana olila ni era ita? | klausimas na / klausiamasis žodis |
| 48 | Ar meistras valgo maistą. | Na ava ola ita? | klausimas na / klausiamasis žodis |
| 49 | Ar tėtis valgo obuolį sode. | Na ata olola ni elena ita? | klausimas na / klausiamasis žodis |
| 50 | Ar aš geriu arbatą sode. | Na ama olira ni elena ilona? | klausimas na / klausiamasis žodis |
| 51 | Ar jis geria arbatą. | Na ara olira ilona? | klausimas na / klausiamasis žodis |
| 52 | Ar mes geriame arbatą dirbtuvėje. | Na alala olira ni emesa ilona? | klausimas na / klausiamasis žodis |
| 53 | Ar jie geria arbatą prie jūros. | Na alana olira vu ela ilona? | klausimas na / klausiamasis žodis |
| 54 | Ar meistras geria arbatą. | Na ava olira ilona? | klausimas na / klausiamasis žodis |
| 55 | Ar tėtis geria arbatą prie jūros. | Na ata olira vu ela ilona? | klausimas na / klausiamasis žodis |
| 56 | Tu nevalgai obuolį namuose. | Ana olola ni ema ze ita. | neiginys ze |
| 57 | Mes nevalgome obuolį Palangoje. | Alala olola ni eva ze ita. | neiginys ze |
| 58 | Draugas nevalgo obuolį Palangoje. | Ala olola ni eva ze ita. | neiginys ze |
| 59 | Tėtis nevalgo obuolį mieste. | Ata olola ni era ze ita. | neiginys ze |
| 60 | Tu negeri kavą mieste. | Ana olina ni era ze ilona. | neiginys ze |
| 61 | Mes negeriame arbatą sode. | Alala olira ni elena ze ilona. | neiginys ze |
| 62 | Draugas negeria kavą dirbtuvėje. | Ala olina ni emesa ze ilona. | neiginys ze |
| 63 | Tėtis negeria arbatą dirbtuvėje. | Ata olira ni emesa ze ilona. | neiginys ze |
| 64 | Tu neskaitai knygą prie jūros. | Ana olema vu ela ze ilema. | neiginys ze |
| 65 | Mes neskaitome knygą prie jūros. | Alala olema vu ela ze ilema. | neiginys ze |
| 66 | Draugas neskaito knygą namuose. | Ala olema ni ema ze ilema. | neiginys ze |
| 67 | Tėtis neskaito knygą Palangoje. | Ata olema ni eva ze ilema. | neiginys ze |
| 68 | Tu nerašai knygą Palangoje. | Ana olema ni eva ze ilela. | neiginys ze |
| 69 | Mes nerašome knygą mieste. | Alala olema ni era ze ilela. | neiginys ze |
| 70 | Draugas nerašo knygą mieste. | Ala olema ni era ze ilela. | neiginys ze |
| 71 | Noriu dirbti. | Ama iru. | geidžiamoji -u |
| 72 | Mes norime dirbti. | Alala iru. | geidžiamoji -u |
| 73 | Norėjau dirbti. | Ama ire iluvi. | noras praeityje: bendratis + iluvi |
| 74 | Norėsiu dirbti. | Ama ire iluvo. | noras ateityje: bendratis + iluvo |
| 75 | Galiu dirbti. | Ama ire iluza. | modalumas: galiu |
| 76 | Privalau dirbti. | Ama pa ire. | modalumas: privalau (pa) |
| 77 | Tu privalai eiti namo. | Ana pa ema ime. | modalumas: privalau |
| 78 | Eik namo! | Ema ime! | liepiamoji -e |
| 79 | Dirbk darbą! | Ora ire! | liepiamoji -e |
| 80 | Neik! | Ze ime! | neigiama liepiamoji |
| 81 | Prašom eiti namo. | Ana ema ime. | mandagi liepiamoji |
| 82 | Draugai eina. | Ala-ma ima. | daugiskaita -ma |
| 83 | Meistrai dirba. | Ava-ma ira. | daugiskaita -ma |
| 84 | Trys draugai eina. | Li ala ima. | skaičius be -ma |
| 85 | Mano namai maži. | Ama-va ema ulema. | posesyvas -va |
| 86 | Draugo automobilis naujas. | Ala-va osa ulena. | posesyvas -va |
| 87 | Tavo telefonas brangus. | Ana-va ona uliva. | posesyvas -va |
| 88 | Namas didesnis už butą. | Ema mo ulela ta elala. | palyginimas mo...ta |
| 89 | Butas mažesnis už namą. | Elala me ulela ta ema. | palyginimas me...ta |
| 90 | Didžiausias namas. | Ema mo-ra ulela. | aukščiausiasis mo-ra |
| 91 | Jei tu eisi, aš eisiu. | Ka ana imo, ama imo. | sąlyga ka + būsimasis |
| 92 | Jei dirbsi, gausi pinigų. | Ka ana iro, ana oma ino. | sąlyga ka |
| 93 | Aš dirbu namuose. | Ama ora ni ema ira. | prielinksnis ni (vieta) |
| 94 | Aš einu į miestą. | Ama ti era ima. | prielinksnis ti (kryptis) |
| 95 | Aš einu iš namų. | Ama ri ema ima. | prielinksnis ri (iš) |
| 96 | Knyga ant stalo. | Olema si olala. | prielinksnis si (ant) |
| 97 | Aš einu su draugu. | Ama mi ala ima. | prielinksnis mi (su) |
| 98 | Duodu draugui pinigų. | Ama ti ala oma ila. | naudininkas ti |
| 99 | Namas prie jūros. | Ema vu ela. | prielinksnis vu (prie) |
| 100 | Knyga po stalu. | Olema zu olala. | prielinksnis zu (po) |
| 101 | Draugas ir meistras eina. | Ala ma ava ima. | jungtukas ma |
| 102 | Aš neinu, nes esu pavargęs. | Ama ze ima, ta ama una. | jungtukas ta |
| 103 | Aš džiaugiuosi. | Ama uma. | jausmo predikatas |
| 104 | Namas didelis. | Ema ulela. | būdvardžio predikatas |
| 105 | Geras draugas eina. | Ala ulava ima. | būdvardis po daiktavardžio |
| 106 | Labai geras draugas. | Ala ulava ra. | stiprinimas ra |
| 107 | Dešimt pinigų. | Lula oma. | skaičius lula |
| 108 | Dvidešimt pinigų. | Le-lula oma. | skaičius le-lula |
| 109 | Trečia valanda. | Li erola. | laikas |
| 110 | Liepos dešimta. | Lula erina. | data |
| 111 | Rask. Patikrink. Sutvarkyk. | Ive. Ise. Ire. | liepiamoji (FIXA šūkis) |
| 112 | Aš tave myliu. | Ama ana ula. | SOV, papildinys |
| 113 | Tu mane myli. | Ana ama ula. | SOV tvarka skiria veiksnį |
| 114 | Ar galiu eiti? | Na ama ime iluza? | leidimas: na + iluza |
| 115 | Nenoriu dirbti. | Ama ze iru. | neiginys + -u |
| 116 | Kas dirba namuose? | Aona ni ema ira? | klausiamasis aona |
| 117 | Kur tu eini? | Eona ana ima? | klausiamasis eona |
| 118 | Kada tu dirbsi? | Iona ana iro? | klausiamasis iona |
| 119 | Kodėl tu nedirbi? | Uona ana ze ira? | klausiamasis uona |
| 120 | Meistras valgo obuolį dirbtuvėje. | Ava olola ni emesa ita. | SOV, esamasis -a |
