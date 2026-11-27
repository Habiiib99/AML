# Projektlog: AML gruppe 14

> Denne fil i repoet indeholder iterationer fra og med iteration 2. Iteration 0 og 1 står i gruppens egen projektlog (SharePoint / kursusmappen).
> Udkastene er skrevet af Claude Code ud fra koden og output. **Gruppen retter og godkender.**

Fast format: **Hvad gjorde vi → Hvorfor → Hvad fik vi ud af det → Problemer vi løste → Kobling til kurset → Næste skridt.**

---

## Iteration 2: Udforsk data (`notebooks/01_explore_data.ipynb`) _(udkast, ikke godkendt)_

Forklaret version: `expl/01_iteration_explained.ipynb`. Beslutninger: B01 og B02 (`docs/beslutninger/`).

### Hvad gjorde vi?
1. Talte indbrud pr. kalendermåned for Amsterdam (2012-2025) og beregnede andelen i okt-mar. (Første version brugte hele Holland. Se "Oprydning: Amsterdam fra start" nedenfor.)
2. Tjekkede, at filen kun indeholder Amsterdam (517 kvarterer x 177 måneder = 91.509 rækker), og gemte den med år og måned i `data/processed/`.
3. Talte indbrud pr. år i Amsterdam og beregnede ændringen 2012-2019, 2019-2025 og 2012-2025.
4. Lagde månederne sammen til mørkesæsoner (okt-mar, navngivet efter startåret) og beskrev, hvor mange indbrud et kvarter har pr. sæson (median, andel med 0, 90-percentil).
5. Hentede KWB 2024 (`85984NED`) og KWB 2025 (`86165NED`) via CBS' API og gemte en kopi i `data/raw/`. Fandt boligkolonnen (`Woningvoorraad_35`) via CBS' egne kolonnebeskrivelser.
6. Tjekkede, om politiets 517 kvarterkoder findes i KWB, og beskrev fordelingen af antal boliger.
7. Tjekkede kvarterkoderne i KWB 2013-2023 (fakta til B01).
8. **B01:** gruppen valgte boligtal fra KWB 2023 (`85618NED`) som fast nævner for alle sæsoner. KWB 2023 blev hentet og gemt.
9. Lavede en robusthedstest: hotspot-labels med KWB 2023 og med KWB 2025 som nævner (kun træningssæsoner 2013-2020).
10. Beregnede fakta til minimumsstørrelse (kun sæson 2013-2022). **B02:** gruppen valgte minimum 100 boliger.
11. Fjernede den ødelagte `kwb2024.xlsx` og oprettede `.venv` igen.

### Hvorfor?
- Månedsfordelingen skulle vise, om mørkesæsonen er det rigtige tidspunkt for forebyggelse.
- Faldet over tid er drift og påvirker, hvordan target og features skal defineres.
- Sparsiteten pr. sæson viser, hvor meget tilfældigheder fylder, og at små kvarterer er et problem for en rate.
- Target er indbrud pr. 1.000 boliger, så vi skal have antal boliger pr. kvarter, og koderne skal kunne kobles.
- KWB-år og minimumsstørrelse skulle ligge fast, før target bygges i notebook 02.

### Hvad fik vi ud af det? (fakta)
| | |
|---|---|
| Sæson okt-mar | 55,2 % af indbruddene i Amsterdam (2012-2025). Højest i januar og december, lavest i juni. (Hele Holland: ca. 58 %) |
| Fald i Amsterdam | -74,1 % (2012-2025), -42,9 % (2012-2019), -54,7 % (2019-2025) |
| Sparsitet | Median 5 indbrud pr. kvarter i sæson 2012, 1 fra sæson 2020. 24 % med 0 i 2012, ca. 38-39 % i 2020-2022 |
| Kodematch | KWB 2023, 2024 og 2025: 517 af 517. KWB 2013-2022: 0 af 517 (gamle koder, 97 eller 479 kvarterer) |
| Boligtal (KWB 2024) | Median 864. 30 kvarterer med 0 boliger, 102 under 100 |
| Ændring på ét år | 237 af 517 kvarterer ændrede antal boliger fra 1.1.2024 til 1.1.2025. Største: +773 |
| Robusthedstest | 22 af 3.888 labels (0,6 %) skifter mellem KWB 2023 og KWB 2025 |
| Små kvarterer | Kvarterer med 1-99 boliger fik ca. 25 % af hotspot-labels, men har under 1 % af indbruddene. 1 indbrud er nok til hotspot under ca. 96 boliger |
| Efter B02 | 414 kvarterer med. 103 udeladt, svarende til 1,0 % af indbruddene i 2013-2022 |

### Problemer vi løste
| Problem | Årsag | Løsning |
|---|---|---|
| `kwb2024.xlsx` kunne ikke læses | Filen var gemt som tekst med millioner af erstatningstegn | Hentet KWB via API i stedet. Filen fjernet med `git rm` |
| `.venv` kunne ikke oprettes | Der lå en tom **fil** ved navn `.venv`, som var committed ved en fejl | Filen fjernet med `git rm`, miljøet oprettet igen |
| Koder matchede ikke | CBS fylder tekst ud med mellemrum (`"Buurt     "`) | `.str.strip()` |
| KWB 2013 gav en fejl | Kodekolonnen hedder `RegioS` i 2013, ikke `WijkenEnBuurten` | Særskilt kolonnenavn for 2013 |
| Ældre KWB-år kan ikke kobles | Amsterdam fik nye kvarterkoder fra KWB 2023 | B01: fast boligtal fra KWB 2023 |

### Kobling til kurset
- **L2, datakvalitet:** timeliness (hvornår kendes KWB?), consistency (nye kvarterkoder), completeness (0 manglende boligtal), validity (antal boliger som nævner).
- **L2, kobling af datakilder:** Coens app-eksempel. Vi viser, at 517 af 517 kvarterer kan kobles fra KWB 2023.
- **L2, drift:** faldet på 74 % og corona-sæsonerne.
- **L2 og L10, leakage:** KWB *t* var ikke kendt 1. oktober i tidligere sæsoner. Derfor venter KWB-features til ablationen i iteration 4.
- **L7, sparse data:** få indbrud giver store tilfældige udsving, især i små kvarterer.
- **Kapoor & Narayanan (2023):** temporal leakage.

### Næste skridt
- Iteration 3 (`notebooks/02_build_dataset.ipynb`): sæsontabel, target efter B03 og features (B04).
- Gruppen udfylder begrundelserne i B01 og B02 og findings-felterne i notebook 01.
- I rapporten: nævn målefejlen i nybyggeri, de 4 kvarterer med andre grænser i KWB 2023, og at kommunen i drift ville bruge det nyeste KWB eller BAG.

---

## Iteration 3: Byg datasættet (`notebooks/02_build_dataset.ipynb`) _(udkast, ikke godkendt)_

Forklaret version: `expl/02_iteration_explained.ipynb`. Beslutninger: B03 og B04 (`docs/beslutninger/`).

### Hvad gjorde vi?
1. Byggede sæsontabellen (okt-mar, navngivet efter startåret) for 517 kvarterer x 14 sæsoner (2012-2025) og tjekkede, at hver kvarter-sæson har 6 måneder.
2. Lagde boligtal fra KWB 2023 på (B01) og beholdt kun kvarterer med mindst 100 boliger (B02): 414 kvarterer.
3. Beregnede fakta om ties og om en regel om mindst 2 indbrud (sæson 2013-2022). **B03:** fast top-k (41 pr. sæson, tie-regel: flest indbrud, derefter flest boliger) og mindst 2 indbrud.
4. Byggede target for alle sæsoner og tjekkede det mod versionen fra faktadelen (0 afvigelser).
5. Byggede 7 mulige features, der kun bruger data til og med 31. august: lag-features (antal og rate), gennemsnit over 3 sæsoner, april-august samme år, sidste sæsons hotspot-status og rate i wijk og stadsdeel.
6. Beregnede fakta om drift, average precision og korrelation (kun træningssæsoner 2013-2020). **B04:** 7 features som percentiler inden for sæsonen, plus `lag1_hotspot` som 0/1.
7. Lagde baseline-kolonner på: sidste sæsons rate (gain-kurve) og sidste sæsons top 41 (top-k).
8. Gemte `data/processed/model_table.csv` med tidsbaseret split og kørte sanity-tjek.

### Hvorfor?
- Target skal ligge fast, før features og modeller bygges, fordi alt måles mod det.
- Ties og enkeltindbrud i små kvarterer kan gøre target tilfældigt. Det skulle undersøges, før gruppen valgte.
- Features må kun bruge det, kommunen ved den 1. oktober (temporal leakage).
- Indbrud faldt med 74 %, så absolutte tal betyder noget forskelligt fra sæson til sæson (drift). Target er relativt, så features blev også relative.
- Baselinen er det, kommunen kan gøre i dag uden model. Uden den kan modellernes resultater ikke vurderes.

### Hvad fik vi ud af det? (fakta, kun sæson 2013-2022)
| | |
|---|---|
| Ties ved grænsen | Ingen i nogen sæson. Ties findes kun i bunden (op til 106 kvarterer med rate 0) |
| Hotspots pr. sæson | 41 i 2013-2017, derefter 40, 40, 35, 37, 36 |
| Regel om mindst 2 indbrud | Fjerner 17 labels (percentil-version). Alle havde præcis 1 indbrud |
| Andel af indbrud i hotspots | Ca. 19-27 % pr. sæson. 22,2 % i alt (valgt version) |
| Stærkeste enkeltfeature (træning) | `lag1_rate`, AP 0,332. Tilfældig rækkefølge giver ca. 0,1 |
| Drift | Median `lag1_count` faldt fra 7 (2013) til 3 (2020). Puljet top 10 % på rå tal: 92 rækker fra 2013, 12 fra 2020 |
| Modeltabel | 5.382 rækker (414 x 13 sæsoner), 17 kolonner. Train 3.312, validation 828, test 1.242 |
| Klassebalance | Træning 9,7 % hotspots, validering 8,8 % |
| Sanity-tjek | Ingen data efter august, 0 dubletter, 414 rækker pr. sæson, 0 manglende værdier |

### Problemer vi løste
| Problem | Årsag | Løsning |
|---|---|---|
| Percentil-reglen gav 42 og ikke 41 hotspots | pandas interpolerer 90-percentilen mellem to kvarterer | B03: fast top-k med præcis 41 |
| `lag3` mangler for sæson 2013-2014 | Data starter i 2012, så der er kun 1 eller 2 tidligere sæsoner | Gennemsnit over de sæsoner, der findes (B04) |
| 0/1-kolonner blev til 0.0/1.0 | `shift` giver tomme værdier for sæson 2012, og så bliver kolonnen decimaltal | Lavet om til hele tal, efter sæson 2012 er fjernet |
| Risiko for at bruge april-august fra det forkerte år | Sæson *t* slutter i år *t*+1 | Tjekket uafhængigt ud fra `Perioden`-teksten (0 forskelle) |

### Kobling til kurset
- **L2 og L10, leakage:** alle features slutter senest 31. august. Testsæsonerne er ikke brugt til noget.
- **L2, drift:** percentiler inden for sæsonen og et relativt target.
- **L2, ill-conceived target:** reglen om mindst 2 indbrud, og at target er registrerede indbrud (proxy).
- **L4 og L7:** top-k i stedet for en threshold på 0,5. Accuracy er ubrugelig med ca. 10 % hotspots.
- **L6:** tidsbaseret split, aldrig tilfældigt.
- **L7:** baseline = det, man gør i dag.
- **L9:** average precision og cumulative gain som mål for rangering.

### Næste skridt
- Iteration 4 (`notebooks/03_models.ipynb`): B05 (hvilke modeller), derefter B06 (metrik til GridSearch) og B07 (hyperparametre).
- Gruppen udfylder begrundelserne i B03 og B04 og findings-felterne i notebook 02.
- Gruppen bekræfter fortolkningen af baseline (sidste sæsons top 41 uden reglen om mindst 2 indbrud).

---

## Oprydning: Amsterdam fra start (27.11.2026) _(udkast, ikke godkendt)_

### Hvad gjorde vi?
1. Notebook 00 henter nu kun Amsterdam (`BU0363`) og gemmer `data/raw/47022NED_burglary_monthly_amsterdam.csv.gz`. Hentningen af hele landet udgik.
2. Notebook 01 bygger på Amsterdam-filen. Månedsdiagrammet og andelen for okt-mar er nu for Amsterdam (55,2 %). Gruppens finding med landstal er erstattet af tomme felter.
3. Hele landets fil (`47022NED_burglary_monthly_buurt.csv.gz`) er fjernet med `git rm`, da intet bruger den længere.
4. `expl/00` og `expl/01` forklarer nu: hvorfor kun Amsterdam, hvorfor sæsoner og ikke kvartaler, hvorfor sparsitetstabellen bruger antal og target bruger rate, at KWB 2024/2025 kun bruges til kodetjek og robusthedstest, og at sammenlægning af små kvarterer blev fravalgt.
5. Notebooks 00-03 er kørt igen fra top til bund.

### Problemer vi løste
| Problem | Årsag | Løsning |
|---|---|---|
| En ny hentning fra CBS gav andre tal | CBS havde tilføjet oktober 2026 og revideret 36 kvarter-måneder siden 6. november | Amsterdam-filen er lavet som udsnit af den gemte landsfil fra 6. november. Notebook 00 henter kun, hvis filen mangler |

### Hvad fik vi ud af det?
- Modeltabellen er identisk med før (5.382 rækker, alle værdier ens).
- Alle resultater i notebook 03 er uændrede.

---

## Iteration 4: Modeller (`notebooks/03_models.ipynb`) _(udkast, ikke godkendt)_

Forklaret version: `expl/03_iteration_explained.ipynb`. Beslutninger: B05, B06/B07 og B08 (`docs/beslutninger/`).

### Hvad gjorde vi?
1. **B05:** valgte 4 modeller: logistisk regression, beslutningstræ, random forest og `HistGradientBoostingClassifier`. KNN, neurale net og XGBoost/LightGBM blev fravalgt.
2. **B06/B07:** valgte tidsbaseret cross-validation (`TimeSeriesSplit`, 5 folds, én sæson pr. fold, 2016-2020), `average_precision` som metrik, et gitter pr. model og en tie-regel for top 41 med sidste sæsons indbrud (ikke sæsonens egne, som ville være leakage).
3. Fjernede testsæsonerne i første trin af notebooken, så de ikke kan bruges ved en fejl.
4. Tunede alle 4 modeller med `GridSearchCV` i to runder: uden KWB (7 features) og med 2 KWB-kendetegn (andel enfamilieboliger og adressetæthed).
5. Sammenlignede de tunede modeller én gang på valideringssæsonerne 2021-2022 med baseline (sidste sæsons top 41 på rate).
6. Undersøgte, hvor stor en andel af **indbruddene** de 41 udvalgte står for, med referencepunkter (antal-regel, perfekt rate-model, øvre grænse).
7. Beregnede antal dækkede boliger, indbrud pr. 1.000 dækkede boliger og gain-kurver med andel af **boliger** på x-aksen.
8. **B08:** target beholdes, ressourcen måles i boliger, hovedmål = bolig-gain-kurven ved 10 % og indbrud pr. 1.000 dækkede boliger, R1 uden KWB, endelig model = logistisk regression R1. Låst før test.
9. Oprydning "Amsterdam fra start" (se eget afsnit ovenfor) og genkørsel af notebooks 00-03 med uændrede resultater.

### Hvorfor?
- Coen kræver mange modeller, tunet lige grundigt og begrundet (L10).
- Tidsdata må ikke krydsvalideres med almindelig K-fold (L6).
- Ablationen skulle afgøre, om KWB-kendetegn er værd at bruge, når de er fra 2023 og dermed fremtid for de tidlige sæsoner (B01).
- Use case, target og evaluering skal hænge sammen (L10). Det viste sig først, da vi målte andel af indbrud og boliger.

### Hvad fik vi ud af det? (fakta, kun træningsfolds og validering)
| | |
|---|---|
| CV AP (R1) | Logistisk regression 0,347, træ 0,325, random forest 0,366, gradient boosting 0,366 |
| Validering AP (R1) | Baseline 0,196, logistisk regression 0,273, træ 0,263, random forest 0,280, gradient boosting 0,281 |
| Ablation | KWB hævede CV AP med op til 0,015, men sænkede validerings-AP for alle 4 modeller. Fravalgt |
| Overfitting (AP træning mod CV) | Logistisk regression 0,403 mod 0,347. Random forest 0,667 mod 0,366 |
| Ties | Beslutningstræet har kun 30-36 forskellige sandsynligheder pr. sæson |
| Andel af indbrud i de 41 | Modellerne 8,8-10,4 %, rate-baseline 9,0 %, antal-regel 19,9 %, perfekt rate-model 20,0 % |
| Indbrud pr. 1.000 dækkede boliger | Modellerne 3,88-4,25, rate-baseline 3,11, antal-regel 2,32 (hele området ca. 1,9) |
| Indbrud fanget ved 10 % af boligerne | Modellerne 17,1-18,4 %, rate-baseline 15,8 %, antal-regel 12,6 % |
| Endelig model | Logistisk regression R1: `C=100`, `l1_ratio=1` (L1), `class_weight=None` |

### Problemer vi løste
| Problem | Årsag | Løsning |
|---|---|---|
| Tie-reglen fra B03 ville give leakage i top 41 | Sæsonens egne indbrud kendes ikke 1. oktober | Ties brydes med sidste sæsons indbrud, derefter boliger (B06/B07 del 3) |
| `lbfgs` kan ikke L1 eller elastic net | Begrænsning i scikit-learn 1.9.1 | `solver="saga"` |
| Gradient boosting kunne tage et tilfældigt valideringsudsnit | `early_stopping` bruger et tilfældigt split | `early_stopping=False` |
| Target og use case passede ikke sammen | Rate-target vælger kvarterer med høj risiko pr. bolig, men få indbrud i alt | Ressourcen måles i boliger (B08) |
| Advarsler fra joblib i loggen på Windows | Oprydning af arbejdsprocesser | Ingen betydning for resultaterne |

### Kobling til kurset
- **L3, L4:** modelfamilierne (træ, bagging, boosting, logistisk regression).
- **L6:** tidsbaseret cross-validation, regularisering (`C`, `l1_ratio`), overfitting-tjek, testdata holdes væk.
- **L7:** baseline, metrikvalg efter use case, precision og recall.
- **L9:** PR-AUC og cumulative gain (Coens anbefaling til ledere).
- **L10:** "tune all models equally", KISS, sammenhæng mellem use case, data, model og evaluering.
- **Zanger-Tishler:** ejerboliger fravalgt i ablationen.

### Næste skridt
- Iteration 5 (`notebooks/04_evaluation_fairness.ipynb`): B09 (expected value), B10 (grupper til error analysis), B11 (fairness), feature importance og den ene testkørsel.
- Gruppen udfylder begrundelserne for B05-B08 og findings-felterne i notebook 03.
