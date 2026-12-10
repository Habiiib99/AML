# Vores beslutninger og begrundelser (gruppe 14)

Ét samlet overblik over alle beslutninger i projektet. For hver beslutning står det, vi valgte, de vigtigste fakta og det, vi fravalgte. Til sidst er der et felt, hvor **vi selv** skriver begrundelsen.

**Hvorfor det er vigtigt:**
- Rapporten skal forklare **hvad** vi gjorde og **hvorfor**, og hvorfor **ikke** alternativerne (Coen, L10). Begrundelserne her bliver til afsnittene *Data* og *Modelling*.
- Til den mundtlige eksamen (uden AI) spørger Coen "hvorfor gjorde I det?". Kan vi skrive svaret her med egne ord, kan vi også sige det.
- Coens AI-politik: beslutninger og fortolkninger skal være vores egne.

**Sådan skriver I en god begrundelse (2-4 sætninger):**
1. **Hvad** valgte vi?
2. **Hvorfor**, med mindst ét tal fra fakta-boksen.
3. **Hvorfor ikke** det vigtigste alternativ?
4. **Hvilken begrænsning** følger med, og hvor stor er den?

Detaljerne står i de enkelte notater i `docs/beslutninger/`. Claude Code tilføjer et nyt afsnit her, hver gang vi har besluttet noget, men feltet "Vores begrundelse" udfylder **kun vi**.

| Nr. | Emne | Status | Begrundelse skrevet? |
|---|---|---|---|
| B01 | Hvilket KWB-år (boligtal) | Besluttet | ☐ |
| B02 | Minimumsstørrelse for kvarterer | Besluttet | ☐ |
| B03 | Definition af hotspot (top-k, ties, mindst 2 indbrud) | Besluttet | ☐ |
| B04 | Features og relative værdier | Besluttet | ☐ |
| B05 | Hvilke modeller | Besluttet | ☐ |
| B06/B07 | Krydsvalidering, metrik, hyperparametre, KWB-ablation | Besluttet 27.11 | ☐ |
| B08 | Target-spørgsmål (ressource i boliger), metrikker, KWB eller ej, endelig model | Besluttet 27.11 | ☐ |
| B09 | Expected value: forskel mellem model og regler | Besluttet 27.11 | ☐ |
| B10 | Grupper til error analysis | Besluttet 27.11 | ☐ |
| B11 | Fairness: egenskab, kriterium, afbødning | Besluttet 27.11 | ☐ |

---

## B01: Hvilket KWB-år bruger vi til antal boliger?
**Rapportafsnit:** Data
**Beslutning:** Mulighed C. Antal boliger fra **KWB 2023** (CBS-tabel 85618NED) bruges som fast nævner (indbrud pr. 1.000 boliger) for alle sæsoner. KWB-kendetegn som features afventer ablationen i iteration 4.

**Fakta, I kan bruge:**
- Amsterdam fik nye kvarterkoder i 2022. Politiets data bruger de nye 517 kvarterer for alle år.
- KWB 2013-2022 har **0 af de 517 koder** (kun 97 eller 479 gamle områder). **KWB 2023 er det første år** med de nye koder.
- Robusthedstest: med KWB 2025 i stedet for 2023 skifter kun **22 af 3.888 labels (0,6 %)** i træningssæsonerne.
- 4 kvarterer har lidt andre grænser i KWB 2023 end i politiets data.
- I rigtig brug den 1. oktober ville kommunen bruge det nyeste udgivne boligtal (i dag KWB 2025) eller sit eget boligregister (BAG).

**Fravalgt:**
- **A** (ét fast år også til kendetegn med det samme): ville give leakage, fordi kendetegn fra 2023 er fremtid for 2013-2022.
- **B** (det rigtige år for hver sæson): kræver oversættelse af gamle områder med kortdata, tager for lang tid, og fordelingen af boliger er selv et gæt.

**Hjælpespørgsmål:** Hvorfor ikke B? Hvorfor 2023 og ikke 2025? Hvor stor er målefejlen, og hvordan ved vi det?

**Vores begrundelse (egne ord):**
> _..._

---

## B02: Minimumsstørrelse for kvarterer
**Rapportafsnit:** Data
**Beslutning:** Kvarterer med **under 100 boliger** (KWB 2023) udelades i alle sæsoner. **414 kvarterer** er tilbage.

**Fakta, I kan bruge** (kun sæson 2013-2022):
- Typisk grænse for top 10 % var ca. **10 indbrud pr. 1.000 boliger**. Under ca. **96 boliger** er **ét enkelt indbrud** nok til at blive hotspot.
- Kvarterer med 1-49 boliger fik **19 % af hotspot-labels**, men havde kun **0,6 % af indbruddene**.
- Grænsen udelader **103 kvarterer** (mest havn, erhverv og parker) og **1,0 % af indbruddene**. 30 kvarterer har 0 boliger.
- Testsæsonerne er ikke brugt til at vælge grænsen.

**Fravalgt:**
- **Minimum 1:** for meget tilfældig støj.
- **50:** ét indbrud er stadig nok i kvarterer med 50-99 boliger.
- **200:** koster 126 kvarterer og 2,1 % af indbruddene. Støjen i de seneste sæsoner løses i stedet med reglen om mindst 2 indbrud (B03).

**Hjælpespørgsmål:** Hvorfor netop 100? Hvad gør kommunen med de udeladte kvarterer?

**Vores begrundelse (egne ord):**
> _..._

---

## B03: Hvad er et hotspot præcist?
**Rapportafsnit:** Data
**Beslutning:**
- Et hotspot er et af de **41 kvarterer** (10 % af 414) med højest rate pr. sæson (fast top-k).
- Ties ved grænsen brydes med flest indbrud, derefter flest boliger. Det bruges kun til at lave target.
- Et hotspot skal desuden have **mindst 2 indbrud** i sæsonen.

**Fakta, I kan bruge** (sæson 2013-2022):
- Ingen ties ved grænsen i nogen sæson, så tie-reglen har næsten ingen betydning.
- Percentil-reglen gav 42 hotspots, fast top-k giver 41. Det samme antal, som kommunen vælger.
- Reglen om mindst 2 indbrud fjerner **17 af 420 labels**. Alle havde præcis 1 indbrud, og alle ligger i de sparse sæsoner **2018-2022**.
- Hotspots står for **22,8 % af indbruddene**, både med og uden reglen.

**Fravalgt:** Percentil-reglen (passer ikke til, at kommunen vælger et fast antal). Uden reglen om 2 indbrud (støj i de mest sparse sæsoner).

**Hjælpespørgsmål:** Hvorfor top 41 og ikke en threshold på 0,5? Hvorfor er ét indbrud ikke nok?

**Vores begrundelse (egne ord):**
> _..._

---

## B04: Hvilke features, og hvorfor relative værdier?
**Rapportafsnit:** Data (feature engineering)
**Beslutning:**
- **Features:** `lag1_rate`, `lag1_count`, `lag3_mean_count`, `lag3_mean_rate`, `apr_aug_count`, `district_lag1_rate` som **percentiler inden for sæsonen**, plus `lag1_hotspot` (0/1).
- `borough` er ikke feature, men gemmes til error analysis og fairness.
- `lag3` beregnes over de sæsoner, der findes.
- **Baseline:** sidste sæsons top 41 efter rate (altid 41). Gain-kurven rangerer efter `lag1_rate`.

**Fakta, I kan bruge** (kun træning 2013-2020):
- Alle features bruger kun data til og med **31. august** (tjekket to gange).
- Indbrud faldt 74 %. Rangeres rå tal samlet, kommer **92 af de øverste 10 % fra 2013, men kun 12 fra 2020**.
- Styrke for én feature alene (AP, tilfældig ≈ 0,10): `lag1_rate` 0,33, `district_lag1_rate` 0,27, `lag1_hotspot` 0,21, `lag1_count` 0,20, `borough` 0,17.
- `lag1_rate` deler boligtal med target. Det er en lille fejl jf. robusthedstesten i B01.
- Modeltabel: 5.382 rækker (414 kvarterer × 13 sæsoner).

**Fravalgt:** Rå antal og rater (påvirkes af faldet over tid). Bydel som feature (svag og grov).

**Hjælpespørgsmål:** Hvorfor percentiler, når indbrud faldt 74 %? Var alle features kendt 1. oktober? Kan fælles boligtal i feature og target gøre modellen for god?

**Vores begrundelse (egne ord):**
> _..._

---

## B05: Hvilke modeller?
**Rapportafsnit:** Modelling
**Beslutning:** Logistisk regression, beslutningstræ, random forest og `HistGradientBoostingClassifier`.

**Fakta, I kan bruge:**
- De fire dækker kursets familier: parametrisk (L4), ét træ (L3), bagging (L3) og boosting (L3).
- Data: 3.312 træningsrækker, 7 features, ca. 10 % hotspots. Alle modeller skal give en sandsynlighed, fordi kommunen vælger top 41.
- Træmodeller slår typisk neurale net på tabeldata (Grinsztajn et al., 2022).

**Fravalgt:**
- **XGBoost/LightGBM:** samme idé som `HistGradientBoosting`, skal installeres og giver mere tuning.
- **KNN:** grove sandsynligheder og mange ties i top-k.
- **Neurale net:** for få data, svære at forklare.

**Hjælpespørgsmål:** Hvorfor ikke KNN eller et neuralt net? Er random forest bedre, bare fordi den fanger ikke-lineære sammenhænge? (Coen: det argument holder ikke alene.) Hvorfor klassifikation og ikke regression?

**Vores begrundelse (egne ord):**
> _..._

---

## B06/B07: Krydsvalidering, metrik, hyperparametre og KWB-ablation
**Rapportafsnit:** Modelling
**Beslutning:**
- **Opdeling:** `TimeSeriesSplit` med 5 folds inde i træningssæsonerne. Hver fold er præcis én sæson (2016-2020). Modelvalg sker **én gang** på valideringssæsonerne 2021-2022.
- **Metrik i GridSearch:** `average_precision` (PR-AUC).
- **Ties i modellernes top-k:** sidste sæsons indbrud, derefter flest boliger. B03's regel ville være leakage, fordi sæsonens egne indbrud ikke kendes 1. oktober.
- **Tuning:** `GridSearchCV` med et gitter for hver model (42, 120, 54 og 144 kombinationer). `class_weight` tunes for alle. Logistisk regression får skalering inde i en `Pipeline`.
- **KWB-ablation:** kun **andel enfamilieboliger** og **adressetæthed** (KWB 2023).

**Fakta, I kan bruge:**
- Almindelig K-fold ville blande fremtid og fortid (Luis, L6).
- Baseline-AP på validering: 0,17-0,22. En tilfældig rangering giver ca. 0,09.
- `HistGradientBoosting` har `early_stopping=False`, fordi den ellers selv tager et tilfældigt, ikke-tidsbaseret udsnit.
- De to KWB-kendetegn handler om **bygningerne**, ikke beboerne, og ændrer sig næsten ikke (Spearman 0,999 fra 2023 til 2025).

**Fravalgt:**
- `PredefinedSplit` alene (samme sæsoner til tuning og modelvalg).
- ROC-AUC (påvirkes af de mange lette negative).
- Egen precision@41-metrik (for grov).
- `RandomizedSearchCV`.
- Ejerboliger (kan påvirke anmeldelse via forsikring og hænger sammen med indkomst, jf. Zanger-Tishler).
- Bygget før 2000 (CBS har ændret definitionen).

**Hjælpespørgsmål:** Hvordan krydsvaliderede vi uden at bruge fremtiden? Hvorfor passer AP til kommunens beslutning? Har vi tunet alle modeller lige grundigt, selvom de har forskelligt antal kombinationer? Hvorfor er KWB 2023-kendetegn acceptable for 2013?

**Vores begrundelse (egne ord):**
> _..._

---

## B08 (del 2): Kommer KWB-kendetegn med i modellen?
**Rapportafsnit:** Modelling / Results
**Beslutning:** **Runde 1, uden KWB-features.** Modellerne bruger kun de 7 features fra B04. Del 1 (metrikker) og del 3 (endelig model) er ikke besluttet endnu.

**Fakta, I kan bruge** (træningsfolds 2016-2020 og validering 2021-2022):
- **Cross-validation** pegede på, at KWB hjalp lidt: AP +0,012 (logistisk regression), +0,014 (random forest), +0,015 (gradient boosting), +0,001 (træ).
- **Validering** pegede den anden vej: alle 4 modeller fik lavere AP med KWB, fx random forest 0,280 → 0,257 og træet 0,263 → 0,204.
- Valideringssæsonerne var på forhånd reserveret til netop modelvalget (B06).
- Uden KWB undgår vi, at kendetegn fra 2023 bruges for sæsoner fra 2013 (B01).

**Fravalgt:** Runde 2 med andel enfamilieboliger og adressetæthed (KWB 2023).

**Hjælpespørgsmål:** CV og validering var uenige. Hvad stoler vi på, og hvorfor? Hvad siger det om, hvor stabile forskellene er med kun 2 valideringssæsoner? Hvad betyder fravalget for den begrænsning, vi beskrev i B01?

**Vores begrundelse (egne ord):**
> _..._

---

## B08 (target-spørgsmålet): Hvad er kommunens ressource?
**Rapportafsnit:** Introduction / Data / Results
**Beslutning:** **Vej 1.** Target (rate pr. 1.000 boliger, top 41, B03) beholdes. Kommunens ressource måles i **boliger**, ikke kvarterer, fordi forebyggelsen (låsetjek, breve, rådgivning) koster pr. husstand. Modellen er nyttig, når de udvalgte kvarterer dækker **flere indbrud pr. dækket bolig** end de simple regler (sidste sæsons rate og sidste sæsons antal), når **samme andel af boligerne** dækkes.

**Fakta, I kan bruge** (validering 2021-2022, de 414 kvarterer har 473.497 boliger):
- Målt i **kvarterer** (41 stk.) dækker antal-reglen flest indbrud (19,9 %), modellerne kun 8,8-10,4 %. Men antal-reglen dækker 15,9 % af boligerne, modellerne 3,8-5,0 %.
- **Indbrud pr. 1.000 dækkede boliger:** modellerne 3,88-4,25, rate-reglen 3,11, antal-reglen 2,32. Hele området: ca. 1,9.
- **Ved samme andel af boligerne** dækker alle 4 modeller flere indbrud end begge regler, fx ved 10 % af boligerne: modellerne 17,1-18,4 %, rate-reglen 15,8 %, antal-reglen 12,6 %.
- Testdata er ikke rørt. Beslutningen er taget, fordi use casen (pris pr. husstand) passer til boliger, ikke fordi tallene skulle se bedre ud.

**Fravalgt:**
- **Vej 2, skift target til antal:** ville vælge de største kvarterer og passer ikke til en pris pr. husstand.
- **Vej 3, beholde alt og kun nævne det som begrænsning:** use case og evaluering ville ikke hænge sammen (L10).

**Hjælpespørgsmål:** Hvorfor er en bolig den rigtige enhed for kommunens ressource? Hvad hvis en del af forebyggelsen (fx belysning) koster pr. kvarter? Hvordan forklarer vi, at antal-reglen dækker flere indbrud i alt? Hvordan sikrede vi, at vi ikke ændrede målet for at få bedre resultater?

**Vores begrundelse (egne ord):**
> _..._

---

## B08 (del 1): Hvilke metrikker?
**Rapportafsnit:** Results
**Beslutning:**
- **Hovedmål:** gain-kurven med andel af **boliger** på x-aksen, rapporteret ved **10 %** af boligerne (plus 5 % og 20 %), samt **indbrud dækket pr. 1.000 dækkede boliger**.
- **Støttemål:** AP (PR-AUC), precision@41 og andel af hotspots fundet.

**Fakta, I kan bruge** (validering 2021-2022):
- Gain-kurven er Coens egen anbefaling til ledere (L9). Den læses som én sætning: "X % af indbruddene sker inden for Y % af boligerne".
- Indbrud dækket ved 10 % af boligerne: logistisk regression 18,3 %, random forest 18,3 %, træ 18,4 %, gradient boosting 17,1 %, rate-reglen 15,8 %, antal-reglen 12,6 %.
- AP var metrikken i GridSearch (B06), så den bliver som støttemål.
- Med en fast top 41 hænger FP og FN sammen: hvert forkert valgt kvarter tager pladsen fra et hotspot. Derfor er valget mellem precision og recall mindre vigtigt end valget af enhed (boliger).
- 1 hotspot mere eller mindre ændrer precision@41 med 0,024 pr. sæson. Den er grov.

**Fravalgt:** Accuracy (ubalance, ca. 10 % hotspots). Precision@41 og AP som hovedmål (måler kvarterer, ikke boliger). Andel af indbrud i de 41 kvarterer uden hensyn til boliger (belønner store kvarterer).

**Hjælpespørgsmål:** Hvorfor 10 % af boligerne? Hvilken fejl er dyrest for kommunen, FN eller FP, og hvordan afspejler metrikken det? Hvorfor er accuracy ubrugelig her?

**Vores begrundelse (egne ord):**
> _..._

---

## B08 (del 3): Hvilken model er den endelige?
**Rapportafsnit:** Modelling / Results
**Beslutning:** **Logistisk regression R1** (uden KWB). Random forest R1 er nummer to. Beslutningstræet fravælges. Valget er **låst før test**. Test køres kun på logistisk regression og de to baselines (sidste sæsons rate og sidste sæsons antal).

**Fakta, I kan bruge** (validering 2021-2022, R1):

| Model | Indbrud ved 10 % af boligerne | Indbrud pr. 1.000 dækkede boliger | AP | precision@41 | AP træning / CV |
|---|---|---|---|---|---|
| Logistisk regression | 18,3 % | 4,22 | 0,273 | 0,293 | 0,403 / 0,347 |
| Random forest | 18,3 % | 4,12 | 0,280 | 0,329 | 0,667 / 0,366 |
| Beslutningstræ | 18,4 % | 4,25 | 0,263 | 0,341 | 0,512 / 0,325 |
| Gradient boosting | 17,1 % | 3,88 | 0,281 | 0,293 | 0,525 / 0,366 |

- På hovedmålet er de fire modeller næsten lige gode (17,1-18,4 %).
- Logistisk regression er den simpleste og har den mindste forskel mellem træning og CV (0,403 mod 0,347). Random forest har den største (0,667 mod 0,366).
- Bedste parametre for logistisk regression: `C=100`, `l1_ratio=1` (L1), `class_weight=None`.
- Beslutningstræet har kun 34-36 forskellige sandsynligheder pr. sæson, og 6 kvarterer deler sandsynligheden for nr. 41, så tie-reglen afgør en del af udvælgelsen.
- Kun én model testes, så testresultatet ikke kan bruges til at vælge model bagefter (L6).

**Fravalgt:** Random forest (nummer to, mere kompleks og mere overfitting), gradient boosting (lavest på hovedmålet), beslutningstræ (mange ens sandsynligheder).

**Hjælpespørgsmål:** Hvorfor den simpleste model, når de er lige gode (KISS, L10)? Hvorfor kun teste én model? Hvordan læser man koefficienterne, og hvorfor er de ikke årsager (L9)? Hvorfor er `C=100` næsten ingen regularisering, og hvad betyder L1?

**Vores begrundelse (egne ord):**
> _..._

---

## B09: Laver vi expected value, og med hvilke priser?
**Rapportafsnit:** Results / Discussion
**Beslutning:** **Mulighed B.** En tabel med **forskellen** mellem den endelige model og de to regler (sidste sæsons rate og antal), når der dækkes **samme andel af boligerne**. Følsomhed med pris pr. indbrud 1.500 euro og ca. 5.300 euro og effekt 26 % og 10 %. Break-even nævnes kun i én sætning i diskussionen.

**Fakta, I kan bruge** (validering 2021-2022, gennemsnit pr. sæson):
- De 414 kvarterer har 473.497 boliger og 879,5 indbrud pr. sæson.
- Ved 10 % af boligerne (47.350) sker 161,5 indbrud i de boliger, modellen vælger, mod 138,4 (rate-regel) og 110,7 (antal-regel).
- Fordi der dækkes lige mange boliger, er prisen pr. husstand den samme for alle metoder. Den går ud af forskellen, så vi behøver ikke antage den.
- **Pris pr. indbrud:** CBS, Veiligheidsmonitor 2023: median 1.500 euro for tyveri fra bolig. Gennemsnit ca. 5.300 euro (256 mio. euro / 48.000 tilfælde). Kun materiel skade.
- **Effekt:** Vollaard & Van Ours (2011): risikoen for indbrud faldt fra 1,1 % til 0,8 % om året i nybyggeri med indbygget sikring (ca. 26 %). 10 % er vores egen antagelse for breve og rådgivning.
- Mulig motivation til introduktionen (Vollaard & Van Ours 2011): "does not target preventative measures at homes that are most at risk".
- Break-even (én sætning): med disse priser betaler forebyggelsen sig kun ved få euro pr. husstand.

**Fravalgt:**
- **A, ingen expected value:** Coen nævnte expected value som en mulighed (L9), og den gør resultatet konkret for kommunen.
- **C, fuld break-even-tabel:** kræver en antaget pris pr. husstand, som vi ikke har en kilde til (breve, rådgivning).
- **6.600 euro pr. indbrud:** lagde to CBS-linjer sammen, som ikke handler om de samme tilfælde.

**Hjælpespørgsmål:** Hvorfor er forskellen mellem metoderne uafhængig af prisen pr. husstand? Hvad sker der med konklusionen, hvis effekten kun er 10 %? Hvorfor er skaden pr. indbrud sandsynligvis for lav (ikke-materiel skade, politi)?

**Vores begrundelse (egne ord):**
> _..._

---

## B10: Hvilke grupper bruges til error analysis?
**Rapportafsnit:** Results (error analysis)
**Beslutning:** **Mulighed B.** Kvarterstørrelse i 3 grupper (**100-499, 500-999, 1000+** boliger) og **gentagne vs. nye hotspots**. Vises på validering nu og på test i den ene testkørsel. Resultater pr. sæson vises for test. Bydel bruges ikke her, men gemmes til fairness (B11).

**Fakta, I kan bruge** (træning og validering):
- Validering har kun **73 hotspots**. Med 3 størrelsesgrupper bliver det 30, 27 og 16. Pr. bydel ville det være 3-17.
- Gentagne hotspots (også hotspot sidste sæson): 38 % i træning, 23 % i validering. Nye hotspots er altså de fleste.
- Rate-reglen vælger næsten kun sidste sæsons hotspots, så gentagne/nye viser, om modellen finder mere end "sidste års liste".
- Bydel hænger formentlig sammen med indkomst og herkomst, så den hører til fairness-analysen.

**Fravalgt:**
- **A, også bydel:** for få hotspots pr. bydel (3-17) og overlap med fairness.
- **C, også pr. sæson på validering:** endnu flere små tal. Pr. sæson vises i stedet for test.

**Hjælpespørgsmål:** Hvorfor er grupper med få hotspots et problem? Hvad lærer kommunen af, at modellen er god eller dårlig til nye hotspots? Hvorfor holder vi error analysis og fairness adskilt?

**Vores begrundelse (egne ord):**
> _..._

---

## B11: Fairness: følsom egenskab, kriterium og afbødning
**Rapportafsnit:** Results / Discussion
**Beslutning:**
- **Egenskab:** herkomst (andel indbyggere med herkomst uden for Europa, KWB 2023, delt i 3 lige store grupper). Indkomst vises ved siden af som kontrol, men afbødes ikke. Bydel bruges ikke.
- **Kriterium:** TPR pr. gruppe (equal opportunity): andel af gruppens hotspots og indbrud, der dækkes ved 10 % af boligerne. Antal vises altid ved siden af (fx "5 af 16").
- **Afbødning:** gruppe-kvoter i boligbudgettet. Kvoterne fittes kun på validering og bruges uændret på test. Hovedmålet vises før og efter.

**Fakta, I kan bruge** (validering 2021-2022, før afbødning):
- Modellen fandt 58 % af hotspots i kvarterer med lav andel uden for Europa, men 31 % i kvarterer med høj andel (5 af 16). Forskellen (0,27) var større end for rate-reglen (0,18).
- Indkomst og herkomst følges ad (Spearman -0,71), men TPR pr. indkomstgruppe lå tættere (0,48-0,61).
- I træning var hotspots hyppigst i kvarterer med høj andel uden for Europa (13,9 %), i validering sjældnest (5,8 %). Mønsteret er vendt (drift).
- At blive udvalgt er en fordel (forebyggelse), men en hotspot-liste kan også stigmatisere (representational harm, L8).
- Fairness through unawareness virker ikke: modellen bruger ingen herkomstdata, men skævheden opstår alligevel (L8).
- **Efter afbødning (validering):** kvoterne blev 20 % / 15 % / 65 % af boligbudgettet (lav / mellem / høj andel uden for Europa). TPR-forskellen faldt fra 0,27 til 0,07 (høj andel: 7 af 16 mod 5 af 16 før).
- **Prisen:** 28,5 færre dækkede indbrud pr. sæson (160,5 → 132,0, dvs. 18,2 % → 15,0 %). Det er på niveau med rate-reglen (134,5).
- **Ny skævhed på indkomst:** kvarterer med høj indkomst fik fundet 5 af 27 hotspots efter afbødning mod 13 af 27 før, fordi indkomst og herkomst følges ad.
- Kvoterne er valgt på de samme valideringsdata, så resultatet efter afbødning er optimistisk.

**Fravalgt:**
- Demographic parity (selection rate): ville flytte forebyggelse væk fra hotspots.
- Bounded group loss: svær at forklare og mest lavet til regression.
- `ThresholdOptimizer` (øvelse 8): passer ikke til et budget i boliger, og øvelsen fitter den på test, hvilket vi ikke må.
- Bydel: for få hotspots pr. bydel (3-17).

**Forbehold:**
- Kvoter efter herkomst i en kommunal fordelingsregel er juridisk og etisk følsomt (toeslagenaffaire, Selbsts formalism- og solutionism-fælder).
- Kvoterne bygger på 2 sæsoner med få hotspots og et vendt mønster (drift).

**Hjælpespørgsmål:** Hvorfor equal opportunity og ikke demographic parity, når udvælgelse er en fordel? Hvad kostede afbødningen i dækkede indbrud? Ville kommunen kunne bruge en regel med herkomst-kvoter i praksis? Hvad siger det om kvoterne, at mønsteret var vendt mellem træning og validering?

**Vores begrundelse (egne ord):**
> _..._
