# B12: Testplan for den ene testkørsel
**Iteration / notebook:** Iteration 5, `notebooks/04_evaluation_fairness.ipynb` (nyt trin 9 til sidst, kun efter godkendelse)

**Hvorfor skal der vælges nu:** Testsæsonerne 2023-2025 må kun bruges **én gang** (CLAUDE.md 3.1 og 7.1, L6). Derfor skal alt, der skal beregnes på test, ligge fast på forhånd. Der må ikke ændres noget i model, kvoter, metrikker eller grupper bagefter på grund af testresultatet.

**Status:** **Intet er kørt på test.** Planen skal godkendes af gruppen først.

---

## 1. Forudsætninger (tjekkes, før testen køres)
- [ ] B01-B11 er besluttet og står i `docs/BESLUTNINGSLOG.md`.
- [ ] Gruppen har godkendt denne plan (feltet nederst).
- [ ] Alt er committed og pushet. Testkørslen sker i en ren arbejdsmappe.
- [ ] Kvoterne ligger i `data/processed/fairness_quotas_origin.csv` (fittet på validering): lav andel uden for Europa 0,20, mellem 0,15, høj andel uden for Europa 0,65.
- [ ] `model_table.csv` er uændret (5.382 rækker, test = 1.242 rækker = 414 kvarterer x 3 sæsoner).

## 2. Model og baselines
| | Hvad | Detaljer |
|---|---|---|
| **Endelig model** | Logistisk regression R1 | `Pipeline(StandardScaler, LogisticRegression(solver="saga", max_iter=5000, C=100, l1_ratio=1, class_weight=None))`, de 7 features fra B04 |
| **Træning** | **2013-2022** (træning + validering, 4.140 rækker) | Ingen ny tuning. Samme hyperparametre som i B08 (CLAUDE.md 3.1: "træn den valgte model på træning + validering") |
| **Baseline 1** | Rate-reglen | Rangér efter sidste sæsons rate (`baseline_lag1_rate`). Top 41 = `baseline_top41` |
| **Baseline 2** | Antal-reglen | Rangér efter sidste sæsons antal (`lag1_count_pct`), derefter flest boliger |
| **Tie-regel** | For alle rangeringer | Score, derefter sidste sæsons indbrud (`lag1_count_pct`), derefter flest boliger (B06/B07 del 3) |

Random forest (nummer to) og de andre modeller køres **ikke** på test (B08).

## 3. Metrikker (B08)
Alle metrikker beregnes **pr. testsæson (2023, 2024, 2025)** og som gennemsnit af de tre.

**Hovedmål**
1. **Gain-kurve med andel af boliger på x-aksen** (figur), og andel af sæsonens indbrud dækket ved **5 %, 10 % og 20 %** af boligerne (aflæst på kurven som i notebook 03).
2. **Indbrud dækket pr. 1.000 dækkede boliger**, både ved udvælgelsen inden for 10 % af boligerne (som i notebook 04) og ved top 41 (som i B08).

**Støttemål**
3. AP (PR-AUC).
4. precision@41.
5. Andel af hotspots fundet (ved 10 % af boligerne og ved top 41).

**Expected value (B09)**
6. Tabellen med forskellen mellem modellen og hver regel ved 5 %, 10 % og 20 % af boligerne: ekstra indbrud i de dækkede boliger, ekstra forebyggede indbrud og ekstra værdi for effekt 26 % / 10 % og pris 1.500 / 5.300 euro.
7. Én sætning med break-even pr. husstand ved 10 % (til diskussionen).

## 4. Error analysis (B10)
Udvælgelse: inden for 10 % af boligerne. For modellen og begge regler:
- Confusion matrix (rækker = faktisk, kolonner = forudsagt).
- Pr. **kvarterstørrelse** (100-499, 500-999, 1000+ boliger): hotspots, udvalgte, TP, FP, FN, recall, precision, andel af gruppens indbrud og boliger dækket.
- **Gentagne vs. nye hotspots:** antal og recall pr. type.
- Både for de tre testsæsoner samlet og pr. sæson.

## 5. Fairness (B11)
- Grupper: **herkomst** (andel uden for Europa, tertiler) og **indkomst** (tertiler, kontrol). Tertil-grænserne er de samme som på validering (KWB 2023 er fast).
- Pr. gruppe: hotspots fundet og indbrud dækket ved 10 % af boligerne, **altid som "x af y" og som andel** (TPR = equal opportunity).
- **Før afbødning:** én fælles rangering.
- **Efter afbødning:** kvoterne fra `fairness_quotas_origin.csv`, **uændrede**.
- Hovedmålet (indbrud dækket, andel, pr. 1.000 dækkede boliger, hotspots fundet) **før og efter**, så prisen for fairness er synlig.
- Indkomst vises før og efter som kontrol (afbødes ikke).
- **Rate-reglen** pr. gruppe (herkomst og indkomst), kun som sammenligning (afbødes ikke): hotspots fundet ved 10 % af boligerne som "x af y" og som andel.

## 6. Feature importance
- **Permutation importance** (`sklearn.inspection.permutation_importance`, som i øvelse 8) for logistisk regression på testsæsonerne, `scoring="average_precision"`, `n_repeats=30`, `random_state=0`.
- Desuden de standardiserede **koefficienter** fra modellen (de afhænger ikke af test).
- Formuleres som "hænger sammen med", aldrig "forårsager" (L9, CLAUDE.md 7.7).

## 7. Fremgangsmåde
1. Nyt trin 9 i notebook 04: "Single test run". Testrækkerne læses **først her**.
2. Cellerne køres **én gang** fra top til bund. Output gemmes i notebooken og committes med det samme med beskeden `04: single test run (approved B12)`.
3. Der ændres ikke noget i model, kvoter, metrikker, grupper eller tie-regel bagefter. Fejl i koden (fx en tastefejl, der stopper en celle) må rettes, men så skal det stå i projektloggen, hvad der blev rettet, og at testresultatet ikke blev brugt til at ændre noget.
4. Resultaterne rapporteres ærligt, også hvis modellen ikke slår reglerne på test.

## 8. Punkter, gruppen skal bekræfte
| Punkt | Forslag | Hvorfor det skal bekræftes |
|---|---|---|
| a. Kvoterne er fittet med modellen trænet på 2013-2020, men bruges med modellen trænet på 2013-2022 | Brug dem uændret (B11) | Modellen ændrer sig lidt, når den trænes på 2 sæsoner mere. Alternativet (fit kvoter igen) ville kræve nye data, og validering er brugt |
| b. Expected value (B09) beregnes også på test | Ja, som tabel | B09 nævnte ikke datasættet eksplicit |
| c. Permutation importance på test (ikke validering) | Test, med AP | Øvelse 8 gør det på test. Alternativt validering, som allerede er brugt |
| d. Pr. 1.000 dækkede boliger ved både 10 % og top 41 | Begge, 10 % som hovedtal | B08 brugte top 41 i fakta, B10 bruger 10 % |

## Fakta fra validering, der er relevante for testen
(fra notebook 04, trin 5-8. Gennemsnit pr. sæson, 2021-2022)

| Udvælgelse inden for 10 % af boligerne | Indbrud dækket | Andel af indbrud | Pr. 1.000 dækkede boliger | Hotspots fundet (af 36,5) |
|---|---|---|---|---|
| Model, før afbødning | 160,5 | 18,2 % | 3,42 | 18,5 |
| Model, efter afbødning (kvoter) | 132,0 | 15,0 % | 2,91 | 14,5 |
| Rate-regel | 134,5 | 15,3 % | 2,93 | 12,5 |
| Antal-regel | 109,5 | 12,5 % | 2,38 | 3,0 |

| Herkomst | Før: hotspots fundet | Efter: hotspots fundet |
|---|---|---|
| Lav andel uden for Europa | 22 af 38 (0,579) | 15 af 38 (0,395) |
| Mellem | 10 af 19 (0,526) | 7 af 19 (0,368) |
| Høj andel uden for Europa | 5 af 16 (0,312) | 7 af 16 (0,438) |
| **Største forskel** | **0,267** | **0,069** |

| Indkomst (kontrol) | Før | Efter |
|---|---|---|
| Lav indkomst | 10 af 21 (0,476) | 10 af 21 (0,476) |
| Mellem indkomst | 14 af 23 (0,609) | 14 af 23 (0,609) |
| Høj indkomst | 13 af 27 (0,481) | **5 af 27 (0,185)** |

- Afbødningen mindsker forskellen på herkomst fra 0,27 til 0,07, men koster ca. 28,5 dækkede indbrud pr. sæson (18,2 % → 15,0 % af indbruddene). Efter afbødning ligger modellen på niveau med rate-reglen.
- Afbødningen **skaber en ny skævhed på indkomst**: kvarterer med høj indkomst får fundet 5 af 27 hotspots mod 13 af 27 før. Det skyldes, at de to egenskaber følges ad (-0,71).
- Kvoterne er valgt på de samme valideringsdata, så resultatet efter afbødning på validering er optimistisk. Testen viser, om de holder.

## Hvad Coen kunne spørge om til eksamen
1. "Hvordan sikrede I, at testdata kun blev brugt én gang?"
2. "Hvorfor trænede I den endelige model på 2013-2022 før testen?"
3. "Afbødningen skabte en ny skævhed på indkomst. Hvad ville I anbefale kommunen?"

## Teknisk vurdering
- Planen følger B01-B11 og CLAUDE.md 3.1 og 7.1. Punkterne i afsnit 8 er de eneste steder, hvor der stadig er et valg. Forslagene står i tabellen.
- Den nye skævhed på indkomst efter afbødning bør nævnes i rapporten uanset testresultatet. Kvoterne ændres ikke, fordi B11 er besluttet og testen skal køres med de låste valg.
- **Valget er gruppens.**

**Gruppens godkendelse af testplanen:**

Godkendt 27.11.2026 af Habib Lemar Ahmad og Kenneth Blicher.

- **a.** Kvoterne (20/15/65 %) bruges uændret med modellen trænet på 2013-2022.
- **b.** Ja, expected value beregnes også på test.
- **c.** Permutation importance på test, `scoring="average_precision"`, `n_repeats=30`, `random_state=0`.
- **d.** Indbrud pr. 1.000 dækkede boliger ved både 10 % af boligerne og top 41, med 10 % som hovedtal.

**Tilføjelse (godkendt sammen med planen):** Rate-reglens hotspots fundet pr. gruppe vises kun som sammenligning (rate-reglen afbødes ikke), både for herkomst og indkomst, altid som "x af y" og som andel, ved 10 % af boligerne.
