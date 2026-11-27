# B01: Hvilket KWB-år, og hvordan bruges det?
**Iteration / notebook:** Iteration 2, `notebooks/01_explore_data.ipynb`, trin 4

**Hvorfor skal der vælges nu:** Antal boliger (`Woningvoorraad`) fra KWB er nævneren i vores target (indbrud pr. 1.000 boliger). Vi kan ikke bygge target i notebook 02 eller vælge minimumsstørrelse (B02), før vi ved, hvilket års boligtal vi bruger. Samme valg afgør, om og hvordan KWB-kendetegn senere kan bruges som features.

KWB bruges til to forskellige ting, og de kan godt besluttes hver for sig:
1. **Nævneren i target** (antal boliger). Target kendes først efter sæsonen, så her er spørgsmålet mest **målefejl**.
2. **Features** (fx WOZ-værdi, andel lejeboliger, indkomst). Her er spørgsmålet **temporal leakage**: hvad vidste man 1. oktober?

**Mulighederne:**

| | A: Ét fast KWB-år med nye koder for alle sæsoner | B: Sæson *t* bruger KWB *t*-1 (punkt-i-tid), med kodemapning | C: Fast år til nævneren, punkt-i-tid eller ingen KWB til features |
|---|---|---|---|
| **Hvad det betyder i praksis** | Fx KWB 2023 eller 2024 (517/517 koder matcher) bruges som boligtal og kendetegn for alle sæsoner 2012-2025 | Hver sæson får sit eget KWB-år. KWB 2012-2022 bruger gamle koder (97 eller 479 kvarterer), som skal oversættes til de 517 nye koder | Boligtal fra ét fast år (fx KWB 2023) til target. KWB-features bygges først efter ablation (iteration 4), og hvis de bruges, vælges en regel for dem særskilt |
| **Fordele** | Enkelt. Ingen mapning. Ingen kvarterer falder fra. Samme grænser som politiets data (2025-grænser) | Renest i forhold til timeliness (L2) og leakage (L10). Boligtal passer til den enkelte sæson, også i nybyggeri | Enkel nævner nu. Leakage-spørgsmålet for features skubbes til det tidspunkt, hvor vi ved, om KWB-features overhovedet hjælper |
| **Ulemper og risici** | Tidlige sæsoner og testsæson 2023 får fremtidige oplysninger, hvis KWB bruges som features. Boligtal er forkert for tidlige sæsoner i kvarterer med meget nybyggeri (fx Noord, IJburg) | Ingen officiel kodenøgle fra gamle til nye buurten fundet i KWB-tabellerne. Mapning kræver geodata (kvartergrænser) og fx `geopandas`, som ikke er i kurset. 2013-2015 har kun 97 enheder mod 517, så tal skal fordeles ud, hvilket selv giver målefejl. Meget tid | Nævneren har stadig målefejl i tidlige sæsoner (som A). Skal forklares tydeligt, hvorfor nævner og features behandles forskelligt |
| **Konsekvens for resten af projektet** | Notebook 02 kan bygges med det samme. Leakage skal nævnes som begrænsning i rapporten | Notebook 02 forsinkes. Ekstra datakilde og nyt bibliotek. Mere at forklare til eksamen | Notebook 02 kan bygges med det samme. Iteration 4 runde 1 uden KWB-features (som planlagt), runde 2 afgør resten |
| **Kobling til kurset** | L2: datakvalitet (timeliness). L10: leakage type 1. Kapoor & Narayanan (2023) | L2: timeliness, "det er svært at koble datakilder" (app-eksemplet). L3.1: temporal leakage | L2 og L10 som A og B. Zanger-Tishler (2024): en feature kan forbedre proxyen uden at forbedre målet, så ablation er en god grund til at vente |

**Fakta fra data, der er relevante:** (fra notebook 01, trin 4. Ingen indbrudstal fra testsæsonerne er brugt)
- KWB 2024 (`85984NED`) og KWB 2025 (`86165NED`): **517 af 517** politikoder findes, og der er ingen ekstra KWB-koder. Alle rækker er niveau `Buurt`.
- `Woningvoorraad` er ifølge CBS' egen beskrivelse "het totale aantal woningen op 1 januari van het desbetreffende jaar". KWB 2024 = boliger pr. 1. januar 2024.
- Kodematch for ældre KWB-år (de 517 politikoder):

  | KWB-år | Amsterdam-kvarterer i KWB | Politikoder fundet |
  |---|---|---|
  | 2013-2015 | 97 | 0 |
  | 2016-2022 | 479 | 0 |
  | 2023 | 517 | 517 |
  | 2024, 2025 | 517 | 517 |

  De gamle koder er numeriske (`BU03630000`), de nye har bogstaver (`BU0363AA01`). **KWB 2023 er det første år med de nye koder.**
- KWB 2012 ligger i en samlet tabel for 2009-2012 (`70904ned`). Den er ikke tjekket, men bruger med sikkerhed gamle koder.
- KWB 2026 (`86358NED`) findes allerede, men `Woningvoorraad` er tom for alle Amsterdam-rækker (tjekket 27.11.2026).
- Med regel B ("*t*-1") betyder det: træningssæsoner 2013-2020 og valideringssæsoner 2021-2022 bruger KWB 2012-2021, dvs. **alle** trænings- og valideringssæsoner kræver mapning. Testsæson 2023 bruger KWB 2022 (gamle koder), testsæson 2024-2025 bruger KWB 2023-2024 (nye koder).
- Boligtal ændrer sig: fra 1.1.2024 til 1.1.2025 ændrede **237 af 517** kvarterer antal boliger. Største ændring: `BU0363MQ07` fra 425 til 1.198 boliger (+773). Over 10 år vil forskellene være større i nybyggeriområder.
- 4 kvarterer i KWB 2024 har ændrede grænser i forhold til KWB 2023 (indikator = 3): `BU0363SA01`, `BU0363SA02`, `BU0363TK02`, `BU0363TK03`.
- CBS reviderer tabellerne: KWB 2024 og 2025 er begge senest ændret 15.10.2026 (CBS-katalogets `Modified`). Derfor gemmer vi en kopi i `data/raw/`.
- **Ikke verificeret:** præcis hvornår CBS første gang udgiver KWB år *t* (CLAUDE.md siger ca. aug-okt i år *t*). Skal tjekkes, hvis gruppen bygger begrundelsen på det.

**Hvad Coen kunne spørge om til eksamen:**
1. "I brugte boligtal fra 2023/2024 for sæson 2013. Var det tal kendt 1. oktober 2013? Hvad betyder det for jeres resultater?"
2. "Hvordan koblede I politiets kvarterkoder til CBS' kvarterkendetegn, og hvor mange kvarterer faldt fra?"
3. "I et kvarter med meget nybyggeri: bliver raten for høj eller for lav i de tidlige sæsoner, hvis I bruger et senere boligtal?"

**Teknisk vurdering:** B er den mest korrekte, men den er dyr og selv usikker: der findes ingen færdig kodenøgle i KWB, og 2013-2015 har kun 97 enheder, så mapningen ville selv lave målefejl. Teknisk er C det mest praktiske: et fast boligtal fra KWB 2023 (det tidligste år med de nye koder, og derfor tættest på træningssæsonerne) til target, og ingen KWB-features før ablationen i iteration 4 viser, om de hjælper. Målefejlen i nybyggeri skal så nævnes som begrænsning. **Valget er gruppens.**

**Gruppens beslutning:** _(udfyldes af gruppen)_

**Begrundelse med egne ord:** _(udfyldes af gruppen)_
