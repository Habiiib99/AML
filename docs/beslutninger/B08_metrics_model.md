# B08: Endelige metrikker og valg af model
**Iteration / notebook:** Iteration 4, `notebooks/03_models.ipynb`

**Hvorfor skal der vælges nu:** De 4 modeller er tunet (B05-B07) og har fået resultater på valideringssæsonerne 2021-2022. Før vi går videre til error analysis, fairness og test (iteration 5), skal gruppen vælge (1) hvilke metrikker der står i resultattabellen og afgør modelvalget, (2) om KWB-features kommer med (ablation), og (3) hvilken model der er den endelige. Testsæsonerne er **ikke** brugt.

**Grundlag:** Tuning med `TimeSeriesSplit` på 2013-2020 (valideringsfolds 2016-2020), `average_precision`. Hver tunet model er scoret **én gang** på 2021-2022. Top 41 vælges med tie-reglen fra B06/B07 (sidste sæsons indbrud, derefter flest boliger).

---

## Fakta fra data (kun træningsfolds og validering 2021-2022)

### Resultater på validering (gennemsnit af 2021 og 2022)

| Model | Runde | AP | precision@41 | recall@41 | Andel af indbrud i de 41 |
|---|---|---|---|---|---|
| Baseline (sidste sæsons top 41 på rate) | | 0,196 | 0,220 | 0,247 | 9,0 % |
| Logistisk regression | R1 (uden KWB) | 0,273 | 0,293 | 0,328 | 8,8 % |
| Beslutningstræ | R1 | 0,263 | **0,341** | **0,383** | **10,4 %** |
| Random forest | R1 | 0,280 | 0,329 | 0,369 | 9,7 % |
| Gradient boosting | R1 | **0,281** | 0,293 | 0,328 | **10,4 %** |
| Logistisk regression | R2 (med KWB) | 0,259 | 0,293 | 0,328 | 8,5 % |
| Beslutningstræ | R2 | 0,204 | 0,232 | 0,261 | 10,0 % |
| Random forest | R2 | 0,257 | 0,256 | 0,287 | **10,4 %** |
| Gradient boosting | R2 | 0,260 | 0,280 | 0,315 | 10,1 % |

### Cross-validation (træningsfolds 2016-2020) og overfitting

| Model | Runde | CV AP (gns.) | CV AP (spredning) | AP på træningssæsonerne | Bedste parametre |
|---|---|---|---|---|---|
| Logistisk regression | R1 | 0,347 | 0,084 | 0,403 | `C=100`, `l1_ratio=1`, `class_weight=None` |
| Beslutningstræ | R1 | 0,325 | 0,049 | 0,512 | `entropy`, `max_depth=8`, `min_samples_leaf=25`, `class_weight=None` |
| Random forest | R1 | 0,366 | 0,066 | **0,667** | `max_depth=8`, `max_features=1.0`, `min_samples_leaf=10`, `class_weight=None` |
| Gradient boosting | R1 | 0,366 | 0,062 | 0,525 | `learning_rate=0.03`, `max_iter=100`, `max_leaf_nodes=7`, `min_samples_leaf=20`, `l2=0`, `class_weight=None` |
| Logistisk regression | R2 | 0,359 | 0,074 | 0,415 | `C=10`, `l1_ratio=1` |
| Beslutningstræ | R2 | 0,326 | 0,077 | 0,504 | `gini`, `max_depth=6`, `min_samples_leaf=25` |
| Random forest | R2 | 0,380 | 0,068 | 0,675 | `max_depth=8`, `max_features=0.5`, `min_samples_leaf=10` |
| Gradient boosting | R2 | 0,381 | 0,049 | 0,548 | `learning_rate=0.03`, `max_iter=100`, `max_leaf_nodes=7`, `min_samples_leaf=20`, `l2=1` |

- Baseline på træningssæsonerne: AP 0,332 i gennemsnit. På validering: 0,196.
- Ingen model valgte `class_weight="balanced"`.

### Ablation: KWB-features (R1 mod R2)
- **CV siger R2:** logistisk regression +0,012, random forest +0,014, gradient boosting +0,015, træ +0,001.
- **Validering siger R1:** alle 4 modeller har lavere AP med KWB (fx random forest 0,280 → 0,257, træet 0,263 → 0,204).

### Ens sandsynligheder (ties) i top 41
- Beslutningstræ R1: kun 34-36 forskellige sandsynligheder pr. sæson. 6 kvarterer deler sandsynligheden for nr. 41, så tie-reglen afgør en del af udvælgelsen.
- De andre modeller: 361-414 forskellige værdier, og kun 1 kvarter har sandsynligheden for nr. 41 (ingen ties).

### Hvor store er forskellene?
- 1 hotspot mere eller mindre blandt de 41 ændrer precision@41 med 1/41 = 0,024 i én sæson. I gennemsnittet af 2 sæsoner er det 0,012.
- Træet (0,341) og random forest (0,329) i R1 adskiller sig med 0,012, altså **1 kvarter over 2 sæsoner**. Random forest og gradient boosting (0,293) adskiller sig med 3 kvarterer over 2 sæsoner.
- Validering er kun 2 sæsoner, og placeringen skifter mellem dem (fx er træet bedst på precision@41 i 2021, og random forest og træet er lige gode i 2022).

### Vigtigt: andel af indbrud dækket (referencepunkter, validering)
Target er en **rate** (indbrud pr. 1.000 boliger). Modellerne er gode til at finde kvarterer med høj rate, men de 41 kvarterer står kun for 9-10 % af sæsonens indbrud.

| Reference | Andel af indbrud (gns. 2021-2022) | Mulig 1. oktober? |
|---|---|---|
| Bedste model (R1) | 10,4 % | Ja |
| Baseline (sidste sæsons top 41 på **rate**) | 9,0 % | Ja |
| (a) Sidste sæsons top 41 på **antal** indbrud | **19,9 %** | Ja |
| (b) Sæsonens faktiske hotspots (perfekt model for vores target) | 20,0 % | Nej |
| (c) Sæsonens 41 kvarterer med flest indbrud (øvre grænse) | 32,6 % | Nej |

- En enkel regel uden model, (a), dækker dobbelt så stor en andel af indbruddene som alle modellerne.
- Selv en perfekt model for vores target, (b), dækker ikke mere end (a).
- CLAUDE.md definerer projektet som nyttigt, når "de udvalgte kvarterer dækker en større andel af sæsonens indbrud end baseline: sidste sæsons top 10 %". Det afhænger altså af, om baseline og "andel af indbrud" måles på rate eller antal.

### Ekstra fakta: hvor mange boliger dækker de 41 kvarterer? (validering, gns. 2021-2022)
Forebyggelse (belysning, låsetjek, information) sker pr. bolig, så det er relevant, hvor mange boliger de 41 kvarterer har. De 414 kvarterer har i alt 473.497 boliger (KWB 2023). I hele området var der 1,93 (2021) og 1,78 (2022) indbrud pr. 1.000 boliger.

| Reference | Antal boliger i de udvalgte | Andel af alle boliger | Andel af indbrud | Dækkede indbrud pr. 1.000 dækkede boliger |
|---|---|---|---|---|
| Baseline (sidste sæsons top 41 på rate) | 25.541 | 5,4 % | 9,0 % | 3,11 |
| (a) Sidste sæsons top 41 på antal | 75.379 | 15,9 % | 19,9 % | 2,32 |
| Logistisk regression R1 | 18.220 | 3,8 % | 8,8 % | 4,22 |
| Beslutningstræ R1 | 21.491 | 4,5 % | 10,4 % | **4,25** |
| Random forest R1 | 20.647 | 4,4 % | 9,7 % | 4,12 |
| Gradient boosting R1 | 23.456 | 5,0 % | 10,4 % | 3,88 |
| (b) Faktiske hotspots (perfekt rate-model, ikke muligt) | 25.302 | 5,3 % | 20,0 % | 6,99 |
| (c) Sæsonens 41 med flest indbrud (ikke muligt) | 75.917 | 16,0 % | 32,6 % | 3,78 |

- (b) har gennemsnitligt 36,5 kvarterer, fordi der var 37 og 36 hotspots (reglen om mindst 2 indbrud). Alle andre vælger 41.
- **Antal-reglen (a) dækker flest indbrud, fordi den dækker ca. 3 gange så mange boliger** (15,9 % mod 3,8-5,0 % for modellerne).
- **Pr. dækket bolig dækker modellerne flest indbrud** (3,88-4,25 pr. 1.000), mod 2,32 for antal-reglen og 3,11 for rate-baselinen. Gennemsnittet for hele området er ca. 1,9.

### Ekstra fakta: gain-kurve med andel af boliger på x-aksen (validering, gns. 2021-2022)
Kvartererne sorteres efter score (samme tie-regel), og boligerne lægges sammen. Figuren står i notebook 03. Som tal:

| Reference | Indbrud dækket ved 5 % af boligerne | ved 10 % | ved 20 % | Hotspots fundet ved 10 % af boligerne | ved 20 % |
|---|---|---|---|---|---|
| (a) Sidste sæsons antal | 6,0 % | 12,6 % | 25,5 % | 8,2 % | 20,6 % |
| Baseline (sidste sæsons rate) | 8,0 % | 15,8 % | 27,5 % | 34,3 % | 48,0 % |
| Logistisk regression R1 | 10,4 % | 18,3 % | 29,7 % | 50,6 % | 62,3 % |
| Beslutningstræ R1 | **11,1 %** | **18,4 %** | 29,0 % | 53,9 % | 63,0 % |
| Random forest R1 | 10,8 % | 18,3 % | **30,6 %** | **57,5 %** | **72,5 %** |
| Gradient boosting R1 | 10,8 % | 17,1 % | 30,3 % | 49,2 % | **72,5 %** |

- Når kommunen dækker **samme antal boliger**, dækker alle 4 modeller flere indbrud end begge baselines, ved 5 %, 10 % og 20 % af boligerne.
- Antal-reglen er svagest pr. bolig. Den dækker mange indbrud i alt, fordi den vælger store kvarterer.
- En diagonal (samme risiko for alle boliger) ville give 5 %, 10 % og 20 %.
- **Det ændrer spørgsmålet til del 1:** skal kommunens ressource måles i **antal kvarterer** (41) eller i **antal boliger**, der kan dækkes?

---

## Del 1: Hvilken metrik afgør modelvalget, og hvad står i resultattabellen?

| | A: AP (PR-AUC) | B: precision@41 / recall@41 | C: Andel af indbrud i de 41 |
|---|---|---|---|
| **Hvad det betyder i praksis** | Hvor godt hele rangeringen sætter hotspots øverst. Samme metrik som GridSearch (B06) | Hvor mange af de 41 udvalgte er rigtige hotspots | Hvor stor en del af sæsonens indbrud der sker i de 41 udvalgte |
| **Bedste model (R1)** | Gradient boosting 0,281 (random forest 0,280) | Beslutningstræ 0,341 (random forest 0,329) | Træ og gradient boosting 10,4 % |
| **Fordele** | Konsistent med tuningen. Kontinuert, mindre støj | Præcis kommunens beslutning (41 kvarterer) | Tættest på kommunens egentlige mål (forebygge indbrud) |
| **Ulemper og risici** | Ikke præcis "top 41" | Grov (trin på 0,024 pr. sæson). Afhænger af tie-reglen for træet | Modellerne er ikke trænet til det. Afhænger af antal, ikke rate, så den passer dårligt til target |
| **Kobling til kurset** | L9 (PR), L7 ("tune around the metric") | L7 (precision og recall), L9 (cumulative gain) | L7 (forretningsværdi), L10 (sammenhæng mellem use case og evaluering) |

**FN eller FP?** Med en fast top 41 hænger de to fejl sammen: hvert forkert valgt kvarter (FP) tager pladsen fra et hotspot, der så overses (FN), når der er mindst 41 hotspots. recall@41 er derfor precision@41 x 41 / antal hotspots. Valget mellem precision og recall betyder mindre her end valget mellem "hotspots fundet" og "indbrud dækket".

**Gain-kurven** (hovedmålet i CLAUDE.md) vises i notebooken for validering. Den viser "andel af hotspots fundet". Den kan også laves for "andel af indbrud dækket".

## Del 2: Kommer KWB-features med?

| | A: R1, uden KWB | B: R2, med de 2 KWB-features |
|---|---|---|
| **Fakta** | Bedre på validering for alle 4 modeller | Bedre i CV for 3 af 4 modeller (+0,012 til +0,015) |
| **Fordele** | Enklere. Ingen problemer med, at KWB 2023 er fremtid for 2013-2022 (B01) | Lidt bedre på 5 træningssæsoner |
| **Ulemper** | Ikke det, CV pegede på | Dårligere på de 2 sæsoner, der er reserveret til modelvalg (B06). Ekstra begrænsning i rapporten |
| **Kobling** | L10 (KISS), Zanger-Tishler | L6 (CV) |

## Del 3: Endelig model

| | A: Random forest R1 | B: Gradient boosting R1 | C: Beslutningstræ R1 | D: Logistisk regression R1 |
|---|---|---|---|---|
| **Validering: AP / precision@41 / indbrud** | 0,280 / 0,329 / 9,7 % | 0,281 / 0,293 / 10,4 % | 0,263 / 0,341 / 10,4 % | 0,273 / 0,293 / 8,8 % |
| **CV AP (spredning)** | 0,366 (0,066) | 0,366 (0,062) | 0,325 (0,049) | 0,347 (0,084) |
| **Fordele** | Næstbedst på AP og precision@41. Feature importance som i øvelse 8 | Bedst på AP (B06-metrikken). Mindre overfitting end random forest | Bedst på precision@41. Lettest at forklare til kommunen | Enklest (KISS). Koefficienter kan læses |
| **Ulemper og risici** | Størst forskel mellem træning og CV (0,667 mod 0,366) | Lavere precision@41 | Lavest CV AP. Få forskellige sandsynligheder, så tie-reglen afgør en del af top 41 | Lavest andel af indbrud |
| **Kobling** | L3 (bagging), øvelse 8 | L3 (boosting) | L3, øvelse 3 | L4, L6 |

## Hvad Coen kunne spørge om til eksamen
1. "Jeres model finder flere hotspots end baseline, men ikke flere indbrud. Hvad er så værdien for kommunen?"
2. "Hvorfor valgte I denne model, når forskellen til de andre er 1-3 kvarterer over 2 sæsoner?"
3. "CV sagde, at KWB hjalp, men validering sagde det modsatte. Hvad stoler I på, og hvorfor?"
4. "Hvilken fejl er dyrest for kommunen, og hvordan afspejler jeres metrik det?"

## Teknisk vurdering
- **Størst betydning:** referencepunkterne. Med det nuværende target dækker selv en perfekt model kun ca. 20 % af indbruddene, og en enkel regel på antal dækker det samme. Det er et spørgsmål om **sammenhæng mellem use case, target og evaluering** (L10), som gruppen bør tage stilling til, før modellen vælges. Mulighederne spænder fra at beholde target og forklare, at kommunen prioriterer risiko pr. bolig, til at genoverveje B03. Det er gruppens valg, og jeg har ikke ændret noget.
- **Del 1:** AP er konsistent med B06 og mindst støjende. precision@41 og andel af indbrud bør stå ved siden af i resultattabellen.
- **Del 2:** A (R1). Valideringssæsonerne er reserveret til netop dette valg (B06), og R1 er enklere.
- **Del 3:** Forskellene ligger inden for 1-3 kvarterer over 2 sæsoner. Måles der på AP (B06), står random forest og gradient boosting lige. Gradient boosting overfitter mindre. Efter KISS er logistisk regression tæt på.
- **Valget er gruppens.**

**Gruppens beslutning:** _(udfyldes af gruppen)_
- **Target-spørgsmålet: vej 1.** Target (rate, top 41, B03) beholdes. Use casens ressource måles i **boliger**, ikke kvarterer, fordi forebyggelsen (låsetjek, breve, rådgivning) koster pr. husstand. "Nyttig når" er ændret til: de udvalgte kvarterer dækker flere indbrud pr. dækket bolig end de simple regler (sidste sæsons rate og sidste sæsons antal), når samme andel af boligerne dækkes.
- **Del 1 (metrikker):**
  - **Hovedmål:** gain-kurven med andel af **boliger** på x-aksen, rapporteret ved **10 %** af boligerne (plus 5 % og 20 %), samt **indbrud dækket pr. 1.000 dækkede boliger**.
  - **Støttemål:** AP, precision@41 og andel af hotspots fundet.
- **Del 2 (KWB): R1, uden KWB-features.**
- **Del 3 (model):** **Logistisk regression R1** er den endelige model. Random forest R1 er nummer to. Beslutningstræet fravælges pga. de mange ens sandsynligheder.
  - Valget er **låst nu, før test**.
  - Test køres kun på logistisk regression R1 og de to baselines (sidste sæsons rate og sidste sæsons antal).

(Alle dele besluttet 27.11.2026.)

**Begrundelse med egne ord:** _(udfyldes af gruppen)_
