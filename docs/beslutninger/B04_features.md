# B04: Hvilke features, og skal de være relative eller absolutte?
**Iteration / notebook:** Iteration 3, `notebooks/02_build_dataset.ipynb`, trin 5-6

**Hvorfor skal der vælges nu:** Modeltabellen (`data/processed/model_table.csv`) skal have et fast sæt features, før modellerne trænes i iteration 4. Valget af absolutte eller relative værdier afgør, hvordan modellen håndterer det store fald i indbrud over tid (drift).

**Grundlag:** 414 kvarterer (B02), target efter B03. Alle features bruger kun data til og med 31. august i sæsonens startår. **Fakta er kun fra træningssæsonerne 2013-2020.** Valideringssæsonerne er gemt til tuning og modelvalg i iteration 4.

KWB-kendetegn (fx WOZ-værdi, andel lejeboliger) er **ikke** med her. De venter til ablationen i iteration 4 (B01). Det gælder også antal boliger som feature.

## Del 1: Hvilke features?

| Feature | Betydning | AP alene (gns. 2013-2020) | Bemærkning |
|---|---|---|---|
| `lag1_count` | Antal indbrud sidste sæson | 0,198 | Stærkt faldende niveau over tid |
| `lag1_rate` | Indbrud pr. 1.000 boliger sidste sæson | **0,332** | Bruger samme faste boligtal (KWB 2023) som target |
| `lag3_mean_count` | Gns. antal indbrud de seneste 3 sæsoner | 0,199 | Sæson 2013 har kun 1, sæson 2014 kun 2 tidligere sæsoner |
| `apr_aug_count` | Antal indbrud april-august samme år | 0,199 | Nyeste information før 1. oktober |
| `lag1_hotspot` | Var kvarteret hotspot sidste sæson? (0/1) | 0,206 | Svarer til baseline (sidste sæsons hotspots) |
| `wijk_lag1_rate` | Rate i kvarterets wijk sidste sæson (108 wijken) | 0,272 | Kvarterets egne indbrud indgår i wijkens tal |
| `stadsdeel_lag1_rate` | Rate i kvarterets stadsdeel sidste sæson (8 stadsdelen) | 0,167 | Meget grov opdeling |

AP = average precision (PR-AUC) for featuren alene, beregnet inden for hver sæson. Andelen af hotspots er ca. 0,1, så en tilfældig rækkefølge giver en AP på ca. 0,1.

**Spørgsmål til gruppen i del 1:**
- Hvilke af de 7 features kommer med?
- Wijk, stadsdeel eller begge? (korrelation 0,65)
- `lag3_mean_count` for sæson 2013-2014: gennemsnit over de sæsoner, der findes (sådan er den beregnet nu), eller starte træningen i 2015?

## Del 2: Absolutte eller relative værdier?

| | A: Absolutte antal | B: Rater (pr. 1.000 boliger) | C: Relative (percentil inden for sæsonen) |
|---|---|---|---|
| **Hvad det betyder i praksis** | Fx "7 indbrud sidste sæson" | Fx "12 indbrud pr. 1.000 boliger sidste sæson" | Fx "kvarteret lå højere end 85 % af kvartererne sidste sæson" (0-1) |
| **Fordele** | Enkelt. Påvirkes ikke af boligtallet (B01-noten) | Samme skala som target. Stærkeste enkeltfeature (AP 0,332) | Fjerner faldet over tid: samme skala (0-1) i alle sæsoner |
| **Ulemper og risici** | Niveauet falder kraftigt (drift). Puljet giver tidlige sæsoner langt flere høje værdier | Målefejlen i det faste boligtal går både i target og feature. Små kvarterer får høje rater i begge | Mister information om det absolutte niveau. Skal beregnes pr. sæson, også for test (det er tilladt, da det kun bruger sæsonens egne features) |
| **Konsekvens for resten af projektet** | Modellen skal selv håndtere, at "5 indbrud" betyder noget forskelligt i 2013 og 2020 | Skal nævnes som begrænsning sammen med B01 | Drift-argumentet er nemt at forklare i rapporten |
| **Kobling til kurset** | L2: drift | L2: validity. Zanger-Tishler (proxy) | L2: drift. CLAUDE.md: "overvej relative features" |

En mulighed D er at blande: fx både `lag1_count` og `lag1_rate` som percentiler.

## Fakta fra data, der er relevante
(fra notebook 02, trin 5-6. Kun sæson 2013-2020)

*Drift i features (median / 90-percentil pr. sæson):*

| Sæson | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 |
|---|---|---|---|---|---|---|---|---|
| `lag1_count` | 7 / 22 | 5 / 19,7 | 5 / 16 | 5 / 15 | 4,5 / 14,7 | 4 / 12,7 | 3 / 10 | 3 / 9 |
| `apr_aug_count` | 4 / 12 | 4 / 12 | 3 / 10 | 3 / 8,7 | 3 / 9 | 2 / 7 | 2 / 8 | 2 / 5 |

- Når alle 8 træningssæsoner rangeres samlet efter rå `lag1_count`, kommer 92 af de øverste 10 % fra sæson 2013, men kun 12 fra sæson 2020.

*AP pr. sæson (udvalg):*

| Sæson | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 |
|---|---|---|---|---|---|---|---|---|
| Hotspots | 41 | 41 | 41 | 41 | 41 | 40 | 40 | 35 |
| `lag1_rate` | 0,459 | 0,337 | 0,384 | 0,328 | 0,338 | 0,288 | 0,324 | 0,197 |
| `lag1_hotspot` | 0,268 | 0,230 | 0,268 | 0,230 | 0,197 | 0,168 | 0,158 | 0,132 |
| `lag1_count` | 0,269 | 0,191 | 0,209 | 0,173 | 0,285 | 0,156 | 0,205 | 0,096 |

- AP falder over tid for alle features. Sæson 2020 (corona) er lavest.

*Puljet AP (alle 8 sæsoner rangeret samlet):*

| Feature | Rå værdi | Percentil i sæsonen |
|---|---|---|
| `lag1_count` | 0,177 | 0,180 |
| `lag1_rate` | 0,319 | 0,311 |
| `lag3_mean_count` | 0,181 | 0,178 |
| `apr_aug_count` | 0,189 | 0,181 |

- Inden for én sæson giver rå værdi og percentil præcis samme AP (samme rækkefølge). Puljet er forskellen lille for én feature alene.

*Korrelation (Spearman, træning):*
- `lag1_count` og `lag3_mean_count`: 0,89. `lag1_count` og `lag1_rate`: 0,78. `wijk_lag1_rate` og `stadsdeel_lag1_rate`: 0,65. `lag1_hotspot` og `apr_aug_count`: 0,10.

*Tjek for leakage:*
- Seneste måned i `apr_aug_count` er august. Lag-features bruger kun sæson *t*-1 og tidligere (slutter i marts *t*).
- Sæson 2012 har ingen lag-features (ingen sæson før), og den bruges kun som "sidste sæson" for 2013.

## Hvad Coen kunne spørge om til eksamen
1. "Var alle jeres features kendt den 1. oktober?"
2. "Hvorfor brugte I relative (eller absolutte) features, når indbrud faldt med 74 %?"
3. "Sidste sæsons rate og target bruger det samme boligtal. Kan det gøre modellen bedre, end den reelt er?"

## Teknisk vurdering
- **Del 2:** Det rå niveau falder kraftigt, og en model, der lærer af alle sæsoner samlet, ser langt flere høje værdier i de tidlige sæsoner. Percentiler (C) fjerner det problem helt og er nemmest at forsvare over for drift. Målt på én feature alene er forskellen lille, men den kan blive større, når modellen kombinerer flere features og skal bruges på senere sæsoner.
- **Rate eller antal:** `lag1_rate` er klart den stærkeste enkeltfeature, men noget af styrken kan komme af, at den deler nævner med target. Teknisk er det mest robuste at have begge med (fx som percentiler), så ablationen i iteration 4 kan vise, hvad hver bidrager med.
- **Del 1:** `wijk_lag1_rate` er stærkere end `stadsdeel_lag1_rate` (0,272 mod 0,167). `lag1_count` og `lag3_mean_count` ligner hinanden meget (0,89).
- **Valget er gruppens.**

**Gruppens beslutning:**
- **Del 1, features (7):** `lag1_rate`, `lag1_count`, `lag3_mean_count`, `lag3_mean_rate` (ny), `apr_aug_count`, `lag1_hotspot` og `wijk_lag1_rate`.
  - `stadsdeel_lag1_rate` bruges **ikke** som feature. Stadsdeel gemmes som kolonne til error analysis og fairness senere.
  - `lag3` beregnes som gennemsnit over de sæsoner, der findes. Træningen starter i 2013.
- **Del 2:** Percentiler inden for sæsonen for alle numeriske features. `lag1_hotspot` forbliver 0/1.
  - Gruppens begrundelse (kort): target er relativt (top-k inden for sæsonen), så features er også relative. Det gør dem robuste over for drift (faldet på 74 %).
- **Baseline:**
  - Til gain-kurven rangerer baseline efter `lag1_rate` (sidste sæsons rate).
  - Til top-k-udvælgelsen bruges sidste sæsons top 41 (rangeret efter rate med tie-reglen fra B03). **Fortolkning, der skal bekræftes:** baseline vælger altid 41 kvarterer, dvs. *uden* reglen om mindst 2 indbrud. Den adskiller sig derfor fra `lag1_hotspot`, som har 35-41 pr. sæson.

**Begrundelse med egne ord:** _(udfyldes af gruppen)_
