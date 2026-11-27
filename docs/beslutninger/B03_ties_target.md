# B03: Ties og target-definition
**Iteration / notebook:** Iteration 3, `notebooks/02_build_dataset.ipynb`, trin 3

**Hvorfor skal der vælges nu:** "Top 10 % af kvartererne målt på indbrud pr. 1.000 boliger" kan skrives i kode på flere måder, og de giver ikke helt de samme hotspots. Target skal ligge fast, før vi bygger features og træner modeller, fordi alle resultater måles mod det.

**Grundlag:** 414 kvarterer med mindst 100 boliger (B02), boligtal fra KWB 2023 (B01), kun sæson 2013-2022. Ingen testsæsoner.

Beslutningen består af to dele, som kan vælges hver for sig:
- **Del 1:** hvordan "top 10 %" og ties ved grænsen håndteres.
- **Del 2:** om et hotspot desuden skal have mindst 2 indbrud i sæsonen.

## Del 1: Hvordan "top 10 %" og ties håndteres

| | A: Percentil-regel (`>=` 90-percentilen) | B: Fast top-k (præcis 10 %, afrundet) |
|---|---|---|
| **Hvad det betyder i praksis** | Hotspot, hvis raten er mindst lige så høj som sæsonens 90-percentil. Kvarterer præcis på grænsen tæller med | Præcis k = 41 hotspots pr. sæson (10 % af 414, afrundet). Ties brydes ved flest indbrud, derefter flest boliger |
| **Antal hotspots pr. sæson (2013-2022)** | 42 i alle sæsoner | 41 i alle sæsoner |
| **Fordele** | Enkel at forklare ("over 90-percentilen"). Ingen vilkårlig tie-breaker | Samme antal som de kvarterer, kommunen vælger (top-k). Så er precision@k og recall@k det samme tal, hvilket gør evalueringen lettere at forklare |
| **Ulemper og risici** | Antallet kan svinge, hvis der kommer ties på grænsen. 42 er lidt over 10 %, fordi pandas interpolerer percentilen | Tie-breakeren er et valg, der skal begrundes. "Flest indbrud først" favoriserer større kvarterer |
| **Konsekvens for resten af projektet** | Target og top-k-udvælgelsen kan have lidt forskellig størrelse | Target og top-k-udvælgelsen har samme størrelse |
| **Kobling til kurset** | L4: "hvorfor top 10 % i stedet for en threshold på 0,5?" L9: cumulative gain | L7: precision og recall. L9: cumulative gain ved begrænsede ressourcer |

Den strikse version af A (`>` 90-percentilen, ties uden) er ikke en selvstændig mulighed her. Den gav præcis de samme hotspots som `>=` i alle 10 sæsoner, fordi der ikke var nogen ties på grænsen (se fakta).

## Del 2: Ekstra regel om mindst 2 indbrud

| | Uden regel | Med regel: hotspot kræver også mindst 2 indbrud |
|---|---|---|
| **Hvad det betyder i praksis** | Kun raten afgør | Et kvarter i top 10 % med kun 1 indbrud er ikke hotspot. Pladsen fyldes ikke op af andre |
| **Antal hotspots pr. sæson** | Fast (42 med A, 41 med B) | 2013-2017: uændret. 2018-2022: 36-41 med A, 35-40 med B |
| **Fordele** | Én regel. Fast andel hotspots i hver sæson | Ét enkelt tilfældigt indbrud kan ikke gøre et kvarter til hotspot. Mindre støj i target |
| **Ulemper og risici** | I sæson 2022 er 1 indbrud nok til hotspot i kvarterer med op til ca. 225 boliger (1.000 / 4,43) | Antallet af hotspots svinger fra sæson til sæson. Reglen blander et absolut tal (2) med et relativt mål (top 10 %), så den rammer flere kvarterer, jo lavere niveauet er (drift) |
| **Konsekvens for resten af projektet** | Klassebalancen er den samme i alle sæsoner | Klassebalancen ændrer sig over tid. Den skal tjekkes og nævnes, især hvis faldet fortsætter |
| **Kobling til kurset** | L2: validity (måler target det, vi tror?) | L2: ill-conceived target, drift. L7: sparse data giver fejl ved høje værdier |

En tredje variant er ikke beregnet: med reglen, men hvor pladsen fyldes op med det næste kvarter, der har mindst 2 indbrud. Så er antallet fast igen. Sig til, hvis den skal med.

## Fakta fra data, der er relevante
(fra notebook 02, trin 3. Kun sæson 2013-2022, 414 kvarterer)

*Ties ved grænsen:*
- I ingen af de 10 sæsoner ligger et kvarter præcis på 90-percentilen. Rater har forskellige nævnere, så ties ved grænsen er sjældne. `>=` og `>` giver derfor de samme 42 hotspots.
- Antallet af kvarterer med rate 0 steg fra 41 (2013) til 100-106 (2020-2022). Ties findes altså, men i bunden, ikke ved grænsen.
- 90-percentilen af raten faldt fra 16,27 (2013) til 4,43 (2022) indbrud pr. 1.000 boliger.

*Antal hotspots pr. sæson:*

| Sæson | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | I alt |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A (percentil) | 42 | 42 | 42 | 42 | 42 | 42 | 42 | 42 | 42 | 42 | 420 |
| A + min. 2 indbrud | 42 | 42 | 42 | 42 | 42 | 41 | 41 | 36 | 38 | 37 | 403 |
| B (top-k) | 41 | 41 | 41 | 41 | 41 | 41 | 41 | 41 | 41 | 41 | 410 |
| B + min. 2 indbrud | 41 | 41 | 41 | 41 | 41 | 40 | 40 | 35 | 37 | 36 | 393 |

- Reglen om mindst 2 indbrud fjerner 17 hotspot-labels (version A). **Alle 17 havde præcis 1 indbrud.** De ligger i kvarterer med 109-215 boliger. 3 kvarterer bliver fjernet i to sæsoner: `BU0363SB04` (2018, 2019), `BU0363SE04` (2020, 2022) og `BU0363NE05` (2021, 2022).

*Hotspot-labels pr. størrelsesgruppe (alle 10 sæsoner):*

| Boliger | Kvarterer | A | A + min. 2 | B | B + min. 2 |
|---|---|---|---|---|---|
| 100-199 | 23 | 67 (16,0 %) | 53 (13,2 %) | 67 (16,3 %) | 53 (13,5 %) |
| 200-499 | 55 | 104 (24,8 %) | 101 (25,1 %) | 103 (25,1 %) | 100 (25,4 %) |
| 500+ | 336 | 249 (59,3 %) | 249 (61,8 %) | 240 (58,5 %) | 240 (61,1 %) |

(Procent = andel af alle hotspot-labels i den version.)

*Andel af alle indbrud, som hotspots står for:*

| Sæson | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | I alt |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 25,6 % | 21,0 % | 21,7 % | 22,0 % | 26,7 % | 21,6 % | 22,4 % | 21,3 % | 21,7 % | 20,6 % | 22,8 % |
| A + min. 2 | 25,6 % | 21,0 % | 21,7 % | 22,0 % | 26,7 % | 21,5 % | 22,3 % | 20,6 % | 21,2 % | 20,0 % | 22,8 % |
| B | 25,0 % | 20,5 % | 21,0 % | 21,4 % | 26,3 % | 21,0 % | 22,3 % | 20,8 % | 21,1 % | 19,9 % | 22,3 % |
| B + min. 2 | 25,0 % | 20,5 % | 21,0 % | 21,4 % | 26,3 % | 20,9 % | 22,2 % | 20,1 % | 20,7 % | 19,3 % | 22,2 % |

- Ca. 10 % af kvartererne (hotspots) står for ca. 20-27 % af indbruddene i sæsonen.

## Hvad Coen kunne spørge om til eksamen
1. "Hvorfor top 10 %, og hvordan håndterede I kvarterer med samme rate?"
2. "Kan et kvarter blive hotspot på ét indbrud? Er det et rimeligt target?"
3. "Jeres antal hotspots ændrer sig fra sæson til sæson. Hvad betyder det for modellen og for evalueringen?" (kun relevant med reglen om mindst 2 indbrud)

## Teknisk vurdering
- **Del 1:** Valget mellem A og B betyder lidt i data (42 mod 41 hotspots, ingen ties ved grænsen i 2013-2022). B passer teknisk bedst til use casen, fordi target så har samme størrelse som den top-k, kommunen vælger. Ties kan stadig opstå i senere sæsoner, så der skal være en regel uanset hvad.
- **Del 2:** Reglen fjerner kun 17 af 420 labels, og andelen af indbrud, som hotspots står for, ændrer sig næsten ikke (22,8 % i begge). Reglen fjerner præcis de labels, der kun bygger på ét indbrud. Prisen er, at antallet af hotspots svinger, og at reglen rammer flere kvarterer, jo lavere niveauet bliver. Begge valg kan forsvares. Hvis I vælger reglen, er varianten "fyld pladsen op" værd at overveje, så antallet holdes fast.
- **Valget er gruppens.**

**Gruppens beslutning:**
- **Del 1:** Fast top-k: de 41 kvarterer (10 % af 414, afrundet) med højest rate pr. sæson. Ties brydes ved flest indbrud, derefter flest boliger (tie-reglen godkendt af gruppen).
- **Del 2:** Med reglen om mindst 2 indbrud. Et kvarter i top-k med færre end 2 indbrud er ikke hotspot, og pladsen fyldes ikke op.

**Begrundelse med egne ord:** _(udfyldes af gruppen)_
