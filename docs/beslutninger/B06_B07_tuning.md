# B06 + B07: Tidsbaseret opdeling, metrik til GridSearch og hyperparametre
**Iteration / notebook:** Iteration 4, `notebooks/03_models.ipynb` (ikke startet)

**Hvorfor skal der vælges nu:** Før vi træner de 4 modeller fra B05, skal vi vide (1) hvordan vi deler data op i tid under tuning, (2) hvilken metrik GridSearch skal optimere, (3) hvilke hyperparametre og værdier hver model tunes over, og (4) hvordan top-k håndterer ens sandsynligheder. Coen (L10): alle modeller skal tunes **lige grundigt**.

**Grundlag:** `data/processed/model_table.csv`. Alle fakta er fra trænings- og valideringssæsonerne (2013-2022). Testsæsonerne er ikke brugt.

Notatet har 5 dele. Del 1-4 er B06/B07. Del 5 er forslaget til KWB-kendetegn til ablationen.

---

## Del 1: Tidsbaseret opdeling under tuning

| | A: `PredefinedSplit` (én fold) | B: Voksende vindue inden for træning | C: Voksende vindue over træning + validering |
|---|---|---|---|
| **Hvad det betyder i praksis** | Træn på 2013-2020, tun på 2021-2022. Modellerne sammenlignes også på 2021-2022 | `TimeSeriesSplit(n_splits=5, test_size=414)` på 2013-2020: 5 folds, hvor fold *i* træner på alle sæsoner før og validerer på én sæson (2016, 2017, 2018, 2019, 2020). De tunede modeller sammenlignes bagefter **én gang** på 2021-2022 | Samme idé over 2013-2022 med valideringssæsonerne 2017-2022 (6 folds). Modelvalg ud fra gennemsnittet |
| **Fordele** | Enkelt. Præcis som CLAUDE.md 3.1 beskriver valideringssæsonerne | Tuning og modelvalg bruger **forskellige** data, så modelvalget er ikke for optimistisk. 5 folds giver et mere stabilt valg end én fold. Valideringssæsonerne er "rene", når modellerne sammenlignes | Flest folds. Bruger alle ikke-test-sæsoner |
| **Ulemper og risici** | Samme 2 sæsoner bruges både til at tune og vælge model. Valget kan passe tilfældigt godt til netop 2021-2022 | Den første fold træner kun på 3 sæsoner. Fold 2020 er en corona-sæson | Der er ingen rene data tilbage til modelvalg før test |
| **Konsekvens for resten af projektet** | Ét tal pr. model pr. kombination | Gennemsnit og spredning over 5 folds pr. kombination. Valideringsresultat pr. model til resultattabellen | Kun CV-resultater før test |
| **Kobling til kurset** | L6: train/validation/test. CLAUDE.md 7.3 | L6 (Luis): `TimeSeriesSplit`, start med 5 folds, ingen K-fold på tidsdata. L6 appendiks: CV vælger hyperparametre, én model trænes bagefter på hele træningssættet | L6 |

**Fakta:**
- Hver sæson har præcis 414 rækker. Sorteres træningsdata efter sæson, giver `TimeSeriesSplit(test_size=414)` præcis én sæson pr. fold. Tjekket for 3, 4 og 5 folds:

  | Folds | Valideringssæsoner | Første fold træner på |
  |---|---|---|
  | 3 | 2018, 2019, 2020 | 2013-2017 |
  | 4 | 2017, 2018, 2019, 2020 | 2013-2016 |
  | 5 | 2016, 2017, 2018, 2019, 2020 | 2013-2015 |

- Baseline-resultater svinger meget fra sæson til sæson (se tabellen i del 2). Sæson 2020 (corona) er lavest blandt træningssæsonerne.
- Med alle 3 muligheder refitter `GridSearchCV` bagefter den bedste kombination på alle træningsrækker (`refit=True`).

---

## Del 2: Metrik til GridSearch (B06)

| | A: `average_precision` (PR-AUC) | B: `roc_auc` | C: Egen metrik: precision@41 pr. sæson |
|---|---|---|---|
| **Hvad det betyder i praksis** | Hvor højt hotspots ligger, når kvartererne sorteres efter sandsynlighed. Hele rangeringen tæller, mest toppen | Sandsynligheden for, at et tilfældigt hotspot rangeres over et tilfældigt ikke-hotspot | Andel hotspots blandt de 41 kvarterer med højest sandsynlighed. Præcis kommunens beslutning |
| **Fordele** | Indbygget i scikit-learn. God ved ubalancerede data (ca. 10 % hotspots). Kontinuert, så små forbedringer kan ses | Indbygget. Velkendt (L9) | Passer direkte til use casen |
| **Ulemper og risici** | Ikke præcis det samme som "top 41" | Påvirkes meget af de mange lette negative (bunden af rangeringen), som kommunen ikke bruger. Ser optimistisk ud ved ubalance | Grov: kan kun tage værdier i trin af 1/41 (ca. 0,024) pr. sæson. Skal skrives som egen scorer. Tie-reglen kan ikke bruges inde i en scorer (den kender ikke `lag1_count` og boliger) |
| **Konsekvens for resten af projektet** | precision@41, andel fangede indbrud og gain-kurve rapporteres bagefter (B08) | Som A | GridSearch og rapport bruger samme mål |
| **Kobling til kurset** | L7: "tune around the metric that fits the use case". L9: PR og ranking. Øvelse 8 | L9: ROC/AUC | L7, L9 (cumulative gain ved begrænsede ressourcer) |

**Fakta: baseline (sidste sæsons rate / top 41) pr. sæson**

| Sæson | Split | Hotspots | AP (rangering efter `lag1_rate`) | precision@41 (sidste sæsons top 41) | Andel af indbrud i de 41 |
|---|---|---|---|---|---|
| 2013 | train | 41 | 0,459 | 0,463 | 16,2 % |
| 2014 | train | 41 | 0,337 | 0,415 | 17,9 % |
| 2015 | train | 41 | 0,384 | 0,463 | 14,4 % |
| 2016 | train | 41 | 0,328 | 0,415 | 12,9 % |
| 2017 | train | 41 | 0,338 | 0,366 | 16,9 % |
| 2018 | train | 40 | 0,288 | 0,317 | 17,2 % |
| 2019 | train | 40 | 0,324 | 0,293 | 13,4 % |
| 2020 | train | 35 | 0,197 | 0,244 | 10,8 % |
| 2021 | validation | 37 | 0,169 | 0,220 | 9,3 % |
| 2022 | validation | 36 | 0,224 | 0,220 | 8,8 % |

- Når en sæson har færre end 41 hotspots (reglen om mindst 2 indbrud), kan precision@41 ikke nå 1. Fx max 35/41 = 0,854 i 2020.
- precision@41 og AP følges nogenlunde ad, men ikke altid (fx 2019 og 2022).
- En tilfældig rangering giver en AP på ca. andelen af hotspots (ca. 0,09-0,10).

---

## Del 3: Ens sandsynligheder i top-k (fra B05)

B05 siger, at top-k skal bruge samme tie-regel som B03 (flest indbrud, derefter flest boliger). I B03 er "flest indbrud" **sæsonens egne indbrud**. Dem kender kommunen ikke den 1. oktober.

**Risiko:** Bruger vi sæsonens egne indbrud til at bryde ties i modellernes top-k, vælger vi blandt ens sandsynligheder de kvarterer, der faktisk fik flest indbrud. Det er leakage i evalueringen og gør især beslutningstræet for godt (mange kvarterer i samme blad får samme sandsynlighed).

| | A: Sidste sæsons indbrud (`lag1_count`, rå), derefter flest boliger | B: Sæsonens egne indbrud, derefter flest boliger (ordret B03) | C: Tilfældig rækkefølge med fast `random_state` |
|---|---|---|---|
| **Kendt 1. oktober?** | Ja | **Nej** | Ja |
| **Fordele** | Samme idé som B03 ("flest indbrud først") med oplysninger, kommunen har | Ordret samme regel som target | Neutral |
| **Ulemper** | Ikke helt ordret B03 | Leakage, optimistiske resultater | Resultatet afhænger af tilfældet. Svært at forklare |

**Teknisk vurdering (del 3):** A. B bør ikke bruges.

---

## Del 4: Hyperparametre og værdier (B07)

Fælles for alle 4 modeller:
- Samme opdeling (del 1) og samme metrik (del 2).
- `class_weight`: `[None, "balanced"]` tunes for alle, så ubalancen håndteres ens (CLAUDE.md, iteration 4 punkt 5).
- Fast `random_state=0` for træ, random forest og boosting, så resultaterne kan gentages.
- Kun logistisk regression får `StandardScaler`, og den ligger **inde i en `Pipeline`**, så skaleringen kun fittes på træningsfolden (L1.2, L10). Træer er ligeglade med skala.

### Logistisk regression (`Pipeline`: `StandardScaler` → `LogisticRegression`)
Tjekket i scikit-learn 1.9.1: `penalty` er forældet. `l1_ratio=0` = L2, `l1_ratio=1` = L1, `C=np.inf` = ingen regularisering. Standard-solveren `lbfgs` kan kun L2, så vi bruger `solver="saga"` (kan alle tre) med `max_iter=5000`.

| Parameter | Værdier | Hvorfor |
|---|---|---|
| `C` | 0,001, 0,01, 0,1, 1, 10, 100, `np.inf` | Fra meget stærk til ingen regularisering. Coen (L6): "always apply [regularization], see if they improve" |
| `l1_ratio` | 0, 0,5, 1 | L2, elastic net, L1. L1 kan sætte overlappende features til 0 (fx `lag1_count` og `lag3_mean_count`, korrelation 0,89) |
| `class_weight` | None, "balanced" | Fælles |

Kombinationer: 7 x 3 x 2 = **42**. Med `C=np.inf` (ingen regularisering) betyder `l1_ratio` ingenting, så 6 af kombinationerne er reelt kun 2 forskellige.

Testet på træningsdata: `saga` virker med alle tre `l1_ratio`-værdier og med `C=np.inf`. `lbfgs` giver fejl ved `l1_ratio` 0,5 og 1.

### Beslutningstræ (`DecisionTreeClassifier`)
| Parameter | Værdier | Hvorfor |
|---|---|---|
| `max_depth` | 2, 3, 4, 6, 8, None | Pre-pruning (L3, øvelse 3). Lavt = let at forklare |
| `min_samples_leaf` | 1, 10, 25, 50, 100 | Større blade = mindre overfitting og færre helt ens sandsynligheder |
| `criterion` | "gini", "entropy" | Coen (L3): prøv begge |
| `class_weight` | None, "balanced" | Fælles |

Kombinationer: 6 x 5 x 2 x 2 = **120**.

### Random forest (`RandomForestClassifier`)
| Parameter | Værdier | Hvorfor |
|---|---|---|
| `n_estimators` | 500 (fast) | Flere træer overfitter ikke, de gør kun resultatet mere stabilt. Fast for at spare tid |
| `max_depth` | 4, 8, None | Træernes kompleksitet |
| `min_samples_leaf` | 1, 10, 50 | Som for træet |
| `max_features` | "sqrt", 0,5, 1,0 | Hvor forskellige træerne bliver (1,0 = bagging uden tilfældige features) |
| `class_weight` | None, "balanced" | Fælles |

Kombinationer: 3 x 3 x 3 x 2 = **54**.

### Gradient boosting (`HistGradientBoostingClassifier`)
**Vigtigt:** `early_stopping` sættes fast til `False`. Ellers tager modellen selv et **tilfældigt** valideringsudsnit af træningsdata, og det er ikke tidsbaseret. (Med standarden `"auto"` slås den kun til ved over 10.000 rækker, og vi har 3.312, men vi skriver det eksplicit.)

| Parameter | Værdier | Hvorfor |
|---|---|---|
| `learning_rate` | 0,03, 0,1, 0,3 | Hvor meget hvert nyt træ retter |
| `max_iter` | 100, 300 | Antal træer (erstatter early stopping) |
| `max_leaf_nodes` | 7, 15, 31 | Træernes størrelse |
| `min_samples_leaf` | 20, 50 | Mod overfitting |
| `l2_regularization` | 0, 1 | Regularisering |
| `class_weight` | None, "balanced" | Fælles |

Kombinationer: 3 x 2 x 3 x 2 x 2 x 2 = **144**.

### Lige grundigt?
| | A: `GridSearchCV` med gitrene ovenfor | B: `RandomizedSearchCV` med samme antal forsøg for alle |
|---|---|---|
| **Hvad det betyder** | 42, 120, 54 og 144 kombinationer. Hver model tunes over sine vigtigste parametre med samme logik | Samme gitre, men fx 40 tilfældige kombinationer pr. model (`n_iter=40`, fast `random_state`). LR's 42 er næsten alle |
| **Fordele** | Som øvelse 5-6. Alle kombinationer prøves | Samme "budget" for alle modeller, let at forsvare som lige grundigt |
| **Ulemper** | Forskelligt antal kombinationer pr. model | Ikke alle kombinationer prøves. Tilfældigheden skal forklares |
| **Kobling** | Øvelse 5-6, L6 | L6 slides: `RandomizedSearchCV` |

Med 5 folds (del 1, mulighed B) og gitter A: 42 x 5 = 210, 120 x 5 = 600, 54 x 5 = 270 og 144 x 5 = 720 fits. Data er små (højst 2.898 rækker pr. trænings-fold), så det burde kunne køre på få minutter. Det er ikke målt endnu.

---

## Del 5: Forslag til KWB-kendetegn til ablationen

**Formål (B01, iteration 4 punkt 3):** Runde 1 uden KWB-features, runde 2 med. Ablationen afgør, om KWB er værd at bruge.

**Problemet med tid (B01):** KWB 2023 er fremtid for sæson 2013-2022. Derfor foreslås kun kendetegn, der ændrer sig langsomt, og som handler om **boligmassen**, ikke om beboerne. Tidligere KWB-år kan ikke tjekkes, fordi koderne er anderledes (B01). Vi kan kun tjekke fremad (2023 → 2025).

### Forslag (3 + 1 valgfri)
| Kolonne (KWB 2023) | Hvad CBS måler (egen oversættelse af CBS' beskrivelse) | Mangler (414 kvarterer) | Median (min-max) | Ændring 2023 → 2025 |
|---|---|---|---|---|
| `PercentageEengezinswoning_37` | Andel enfamilieboliger af alle boliger: boliger, der er en hel bygning for sig (fritliggende, dobbelthuse, rækkehuse). Tælledato 1. januar. Kun vist ved mindst 20 boliger | 0 | 3 % (0-100) | Spearman 0,999. Median ændring 0 procentpoint |
| `Koopwoningen_41` | Andel ejerboliger: ejet af beboeren eller brugt som andenbolig. Tælledato 1. januar. Kun vist ved mindst 20 boliger, og hvis ejerforholdet er ukendt for højst halvdelen | 0 | 29 % (0-98) | Spearman 0,992. Median ændring 1 procentpoint |
| `Omgevingsadressendichtheid_126` | Gennemsnitligt antal adresser pr. km² inden for 1 km fra hver adresse i kvarteret, pr. 1. januar. CBS bruger det til at måle, hvor bymæssigt et område er (bolig, arbejde, butikker, udeliv) | 0 | 5.227 (30-12.559) | Spearman 0,999. Median ændring 71 adresser pr. km² |
| *Valgfri:* `BouwjaarVoor2000_46` | Andel boliger bygget før 2000. Tælledato 1. januar. Kun vist ved mindst 20 boliger | 0 | 96 % (0-100) | Kan ikke sammenlignes: i KWB 2025 er inddelingen ændret til "mere end 10 år gammel" |

**Fakta:**
- Korrelation mellem forslagene (Spearman, 414 kvarterer): enfamilieboliger og ejerboliger 0,48, enfamilieboliger og adressetæthed -0,50, ejerboliger og adressetæthed -0,20, bygget før 2000 og de andre mellem -0,05 og 0,26.
- `PercentageMeergezinswoning_38` (flerfamilieboliger) er det modsatte af enfamilieboliger (Spearman -1,00), så kun én af dem skal med.
- Hvis de bruges som percentiler som de andre features, er percentilen den samme i alle sæsoner, fordi KWB 2023 er fast.
- **Bemærk:** kolonnenumrene er forskellige fra år til år (fx `Koopwoningen_41` i 2023, `_47` i 2024 og 2025). Koden skal bruge KWB 2023-navnene.

### Ikke foreslået her, og hvorfor
| Kendetegn | Grund |
|---|---|
| Indkomst (fx `GemiddeldInkomenPerInwoner_81` = `avg_income_per_resident`, `HuishoudensMetEenLaagInkomen_87`) og WOZ-værdi (`GemiddeldeWOZWaardeVanWoningen_36`, 2 mangler) | Kandidater til **følsom egenskab** i fairness-analysen (B11). Handler om beboerne. Kan påvirke, hvor ofte indbrud anmeldes (forsikring), jf. Zanger-Tishler (CLAUDE.md 7.4) |
| Herkomst (fx `BuitenEuropa_19`) | Kandidat til følsom egenskab (B11). Bør ikke være en feature (L8, stigmatisering) |
| Energi- og uddannelseskolonner | Mange manglende værdier (op til 350 af 414) |

**Bemærk om ejerboliger:** andelen af ejerboliger kan hænge sammen med, hvor ofte indbrud anmeldes (forsikring kræver anmeldelse). Den kan altså gøre modellen bedre til at forudsige *registrerede* indbrud uden at forudsige *faktiske* indbrud bedre (Zanger-Tishler). Det skal nævnes, hvis den kommer med.

---

## Hvad Coen kunne spørge om til eksamen
1. "Hvordan krydsvaliderede I uden at bruge fremtiden, og hvorfor ikke almindelig K-fold?"
2. "Hvilken metrik optimerede GridSearch, og hvorfor passer den til kommunens beslutning?"
3. "Har I tunet alle modeller lige grundigt? Hvorfor har boosting flere kombinationer end logistisk regression?"
4. "Var KWB-kendetegnene fra 2023 kendt i 2013? Hvorfor er det acceptabelt?"

## Teknisk vurdering
- **Del 1:** B. Tuning og modelvalg på forskellige data, og valideringssæsonerne er rene, når modellerne sammenlignes.
- **Del 2:** A (`average_precision`). Indbygget, kontinuert og god ved ubalance. precision@41, andel fangede indbrud og gain-kurve rapporteres bagefter i B08.
- **Del 3:** A (`lag1_count`, derefter boliger). B er leakage.
- **Del 4:** Gitrene ovenfor med `GridSearchCV` (A). De følger øvelserne og dækker de vigtigste parametre for hver model.
- **Del 5:** Enfamilieboliger, ejerboliger og adressetæthed. Bygget før 2000 er svagest, fordi CBS har ændret definitionen.
- **Valget er gruppens.**

**Gruppens beslutning:**
- **Del 1 (opdeling):** B. `TimeSeriesSplit(n_splits=5, test_size=414)` på 2013-2020. Modelvalg én gang på 2021-2022.
- **Del 2 (metrik):** A. `average_precision`.
- **Del 3 (ties i top-k):** A. Ties i modellernes top-k brydes med `lag1_count` (rå), derefter flest boliger. B03's regel bruges kun til target.
- **Del 4 (hyperparametre):** A. `GridSearchCV` med gitrene fra notatet.
- **Del 5 (KWB til ablationen):** Kun `PercentageEengezinswoning_37` og `Omgevingsadressendichtheid_126` fra KWB 2023. Ejerboliger og bygget før 2000 udelades.
  - Ejerboliger fravælges, fordi der er risiko for, at andelen påvirker, hvor ofte indbrud anmeldes (Zanger-Tishler), og fordi den hænger sammen med indkomst.

**Begrundelse med egne ord:** _(udfyldes af gruppen)_
