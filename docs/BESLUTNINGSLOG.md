# Beslutningslog

| Nr. | Dato | Emne | Beslutning | Notat |
|---|---|---|---|---|
| B01 | 2026-11-27 | Hvilket KWB-år, og hvordan bruges det? | Mulighed C: antal boliger fra KWB 2023 (`85618NED`) som fast nævner for alle sæsoner. KWB-kendetegn som features venter til ablationen i iteration 4. Mulighed B fravælges | [B01](beslutninger/B01_kwb_year.md) |
| B02 | 2026-11-27 | Minimumsstørrelse for kvarterer (antal boliger) | Mulighed C: minimum 100 boliger (KWB 2023). Kvarterer med færre boliger udelades i alle sæsoner | [B02](beslutninger/B02_minimum_size.md) |
| B03 | 2026-11-27 | Ties og target-definition | Del 1: fast top-k, de 41 kvarterer (10 % af 414, afrundet) med højest rate pr. sæson (ties: flest indbrud, derefter flest boliger). Del 2: hotspot kræver desuden mindst 2 indbrud i sæsonen (ingen opfyldning) | [B03](beslutninger/B03_ties_target.md) |
| B04 | 2026-11-27 | Hvilke features, og relative eller absolutte? | 7 features: `lag1_rate`, `lag1_count`, `lag3_mean_count`, `lag3_mean_rate`, `apr_aug_count`, `lag1_hotspot`, `wijk_lag1_rate`. Numeriske features som percentil inden for sæsonen, `lag1_hotspot` som 0/1. Stadsdeel gemmes til error analysis og fairness. Baseline: rangering efter `lag1_rate`, top-k = sidste sæsons top 41 (altid 41, uden reglen om mindst 2 indbrud) | [B04](beslutninger/B04_features.md) |
| B05 | 2026-11-27 | Hvilke modeller? | Mulighed B: logistisk regression, beslutningstræ, random forest og `HistGradientBoostingClassifier`. Ingen XGBoost/LightGBM. KNN og neurale net fravælges. Top-k bruger samme tie-regel som B03 | [B05](beslutninger/B05_models.md) |
