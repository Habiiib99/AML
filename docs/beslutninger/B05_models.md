# B05: Hvilke modeller, og hvorfor ikke andre?
**Iteration / notebook:** Iteration 4, `notebooks/03_models.ipynb` (ikke startet)

**Hvorfor skal der vælges nu:** Iteration 4 starter med at træne modellerne. Coen (L10) kræver "mange modeller, tunet og begrundet", og at **alle modeller tunes lige grundigt**. Hver ekstra model betyder altså også ekstra tuning (B06, B07). Til eksamen spørger han både "hvorfor denne model?" og "hvorfor ikke de andre?".

**Grundlag:** `data/processed/model_table.csv` fra iteration 3. Kun trænings- og valideringsdata er brugt til fakta.

## De enkelte modeller

| Model | Hvad den er (kort) | Fordele for os | Ulemper og risici | Kobling til kurset |
|---|---|---|---|---|
| **Logistisk regression** | Lineær model, der giver en sandsynlighed | Enkel og gennemsigtig (KISS). Koefficienter kan læses. Regulariseret som standard (`C=1.0`) | Kun additive sammenhænge, medmindre vi selv laver interaktioner eller polynomier | L4, L6 (regularisering, `l1_ratio`), øvelse 4 |
| **Beslutningstræ** | Ét træ med ja/nej-spørgsmål | Meget let at forklare til kommunen | Overfitter og er ustabilt. Giver grove sandsynligheder (mange ens værdier i et blad), hvilket giver ties i top-k | L3, øvelse 3 (pruning, `max_depth`) |
| **Random forest** | Mange træer på tilfældige udsnit (bagging) | Robust, få antagelser, fanger interaktioner. Feature importance som i øvelse 8 | Mindre gennemsigtig. Kan overfitte på små data uden tuning | L3, øvelse 3 og 8 |
| **Gradient boosting (`HistGradientBoostingClassifier`)** | Træer, der bygges ét ad gangen og retter de forriges fejl | Ofte stærkest på tabeldata (Grinsztajn et al., 2022). I scikit-learn, ingen installation | Flere hyperparametre. Let at overfitte uden early stopping | L3 (boosting) |
| **XGBoost / LightGBM** | Andre implementeringer af gradient boosting | Coen (L3): "gradient boosting og XGBoost gør det samme, prøv begge". LightGBM nævnt som tilladt | Skal installeres (ikke i `.venv` i dag). Ligner `HistGradientBoosting` meget | L3 (slides: XGBoost og sparse data) |
| **KNN** | Kigger på de k mest ens kvarter-sæsoner | Enkel idé | Grove sandsynligheder (andel af k naboer), mange ties i top-k. Afstand på percentiler er svær at begrunde | L5, øvelse 5. L10: curse of dimensionality |
| **Neuralt net (MLP)** | Lag af vægtede summer | Kan i princippet alt | Små data (3.312 træningsrækker, 7 features). Træer slår typisk neurale net på tabeldata (Grinsztajn). Svært at forklare | L3 (slides), L10 |

## Mulighederne

| | A: Tre modeller (planen i CLAUDE.md) | B: A + beslutningstræ | C: B + XGBoost (eller LightGBM) |
|---|---|---|---|
| **Hvad det betyder i praksis** | Logistisk regression, random forest, `HistGradientBoosting` | Fire modeller. Træet som simpel, forklarlig reference | Fem modeller. Kræver `pip install xgboost` i `.venv` og i `requirements.txt` |
| **Fordele** | Dækker parametrisk, bagging og boosting. Ingen installation. Mindst tuning | Viser spændet fra simpelt til komplekst (KISS). Træet er let at vise kommunen | Følger Coens "prøv begge" for boosting. "Leave no stone unturned" |
| **Ulemper og risici** | Ingen helt simpel trævariant | Én model mere at tune lige grundigt | Mest tuning. To boosting-modeller, der ligner hinanden. Ekstra pakke, som Coen og censor skal kunne installere |
| **Konsekvens for resten af projektet** | 3 modeller x (uden / med KWB) i ablationen | 4 x 2 | 5 x 2 |
| **Kobling til kurset** | L3, L4, L6 | L3 (pruning), L10 (KISS) | L3 (XGBoost), L10 ("many models") |

Fravalgte modeller (KNN, neuralt net) skal begrundes i rapporten, uanset hvad I vælger.

## Fakta fra data, der er relevante
(fra `model_table.csv`, kun træning og validering)
- **Størrelse:** 3.312 træningsrækker (8 sæsoner x 414) og 828 valideringsrækker (2 x 414).
- **Features:** 7. Seks percentiler mellem 0 og 1 og én 0/1-feature (`lag1_hotspot`). Ingen manglende værdier.
- **Klassebalance:** 320 hotspots i træning (9,7 %) og 73 i validering (8,8 %).
- **Antal forskellige værdier pr. feature (træning):** fra 120 (`apr_aug_count_pct`) til 537 (`district_lag1_rate_pct`). `lag1_hotspot` har 2.
- **Ens rækker:** 3.282 af 3.312 træningsrækker har en unik kombination af features. 47 rækker deler kombination med en anden række, og ingen af dem er hotspots.
- **Korrelation:** nogle features ligner hinanden meget (Spearman 0,89 mellem `lag1_count` og `lag3_mean_count`, se B04). Det betyder noget for, hvordan koefficienter i logistisk regression kan læses.
- **Skala:** features er allerede på samme skala (0-1). Logistisk regression skal stadig standardiseres i en `Pipeline` før regularisering (L6).
- **Pakker:** `xgboost` og `lightgbm` er ikke installeret i `.venv`. Alt andet findes i scikit-learn 1.9.1.
- **Output:** alle modeller skal give en sandsynlighed (`predict_proba`), fordi kommunen vælger top 41, og fordi vi bruger gain-kurve og PR-AUC.

## Hvad Coen kunne spørge om til eksamen
1. "Hvorfor valgte I netop disse modeller, og hvorfor ikke KNN eller et neuralt net?"
2. "Er random forest bedre, fordi den kan fange ikke-lineære sammenhænge?" (L10: argumentet holder ikke alene, fordi en lineær model kan få polynomier. Begrund med fx interaktioner, robusthed og resultat på validering)
3. "Hvorfor klassifikation og ikke regression?" (Coens eget eksempel på et eksamensspørgsmål, L10)

## Teknisk vurdering
- A dækker de tre vigtigste modelfamilier uden ekstra installation.
- B tilføjer en simpel, forklarlig model med lille ekstra arbejde. Det passer til KISS og gør sammenligningen mere komplet.
- C følger Coens "prøv begge" for boosting, men XGBoost ligner `HistGradientBoosting` meget, så gevinsten er usikker, og tuning-arbejdet vokser.
- KNN og neurale net er svagest begrundet for vores data: KNN giver grove sandsynligheder (dårligt for top-k), og neurale net har for få data.
- Teknisk er B det mest afbalancerede. **Valget er gruppens.**

**Gruppens beslutning:** Mulighed B: logistisk regression, beslutningstræ, random forest og `HistGradientBoostingClassifier`. Ingen XGBoost eller LightGBM. KNN og neurale net fravælges med notatets begrundelser.
- **Top-k for modellerne:** når flere kvarterer har samme sandsynlighed, bruges samme tie-regel som i B03 (flest indbrud, derefter flest boliger). Det er især vigtigt for beslutningstræet, hvor alle kvarterer i samme blad får samme sandsynlighed.
  - **Teknisk bemærkning:** "flest indbrud" skal her være en oplysning, der er kendt 1. oktober. Sæsonens egne indbrud kendes først bagefter. Det skal afklares i B06/B07 (se dér).

**Begrundelse med egne ord:** _(udfyldes af gruppen)_
