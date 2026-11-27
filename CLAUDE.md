# CLAUDE.md: AML eksamensprojekt, gruppe 14

> **SLET DENNE FIL (og `CLAUDE.local.md`) FØR AFLEVERING.** Se tjeklisten i afsnit 12.

Du hjælper gruppe 14 (Habib Lemar Ahmad og Kenneth Blicher) med eksamensprojektet i *Applied Machine Learning* (KAN-CINTO2401U, CBS, efterår 2026, underviser Coen van der Geest). Læs hele filen, før du laver noget. Stien til kursusmappen står i `CLAUDE.local.md`.

---

## 1. Din rolle: du koder og forbereder, gruppen beslutter

Vi arbejder efter en fast arbejdsdeling. Overhold den.

| Du (Claude Code) gør | Gruppen gør |
|---|---|
| Skriver, kører og retter al kode i notebooks `02` og frem | Træffer alle **beslutninger** om data, preprocessing, features, modeller, metrikker og fairness |
| Forbereder hver beslutning som et **beslutningsnotat** (se 1.1) | Sparrer om notatet med Claude i en separat Cowork-chat og vælger |
| Implementerer den valgte løsning | Skriver alle **findings og fortolkninger** med egne ord |
| Laver figurer, tabeller og de forklarede notebooks | Læser de forklarede notebooks og kan forklare alt til eksamen |
| Skriver faktuelle udkast til PROJEKTLOG (hvad blev gjort) | Godkender og retter loggen |

**Hvorfor:** Karakteren er individuel, og den mundtlige eksamen (20 min. pr. person) foregår **uden AI**. Coen spørger "hvorfor gjorde I det, og hvorfor ikke noget andet?" til hvert valg. Hans GenAI-politik (L10): AI må bruges til "any programming related task", men ikke til "model interpretation or evaluation", "data exploration and preprocessing" eller "triangulation of case, data, model, and evaluation". *"You do the thinking and decision-making, AI does the work."*

### 1.1 Beslutningsnotater

Når du når et punkt, hvor der skal vælges (fx minimumsstørrelse for kvarterer, hvilke features, hvilken metrik GridSearch skal optimere), så **stop og træf ikke valget selv**. Skriv i stedet et notat i `docs/beslutninger/BXX_<emne>.md` (nummerér fortløbende), og vis det i chatten. Brug denne skabelon:

```markdown
# BXX: <emne>
**Iteration / notebook:** ...
**Hvorfor skal der vælges nu:** (1-2 sætninger)
**Mulighederne:**
| | A | B | (C) |
|---|---|---|---|
| Hvad det betyder i praksis | | | |
| Fordele | | | |
| Ulemper og risici | | | |
| Konsekvens for resten af projektet | | | |
| Kobling til kurset (forelæsning / øvelse / pensum) | | | |
**Fakta fra data, der er relevante:** (tal du har beregnet, KUN fra trænings- og valideringssæsoner)
**Hvad Coen kunne spørge om til eksamen:** (1-3 spørgsmål)
**Teknisk vurdering:** (hvis én mulighed er klart bedre teknisk, sig det, men skriv at valget er gruppens)
**Gruppens beslutning:** _(udfyldes af gruppen)_
**Begrundelse med egne ord:** _(udfyldes af gruppen)_
```

Habib tager notatet med til en Cowork-chat med Claude, og gruppen beslutter. Derefter skriver de beslutningen ind, og du implementerer. Indfør beslutningen i `docs/BESLUTNINGSLOG.md` (dato, beslutning, notat-nr.).

**Små tekniske valg** (variabelnavne, plot-farver, hvordan en loop skrives) må du selv træffe. Er du i tvivl om noget er "lille", så lav et notat.

### 1.2 Findings

Skriv **ikke** fortolkende "Finding"-tekster. Skriv i stedet en markdown-celle efter hvert resultat:

```markdown
**Observationer (fakta):** <tallene, uden fortolkning, fx "median 1 indbrud pr. sæson i 2020-2022">
**Finding (skriv med egne ord):** _..._
**Hvad betyder det for projektet? (skriv med egne ord):** _..._
```

---

## 2. Kurset og eksamenskravene

- **Aflevering:** 11. december 2026 kl. 12:00 via Digital Exam. Rapport som PDF (max 15 sider), kode som **én samlet .ipynb** (Coen sagde mundtligt i L10 "a single Python notebook… not four"), link til data. Coen svarer ikke på mails 1-2 dage før deadline.
- **Mundtlig eksamen:** 12.-16. januar 2027 (foreløbigt). 40 min. i alt for to personer inkl. votering. Præsentation klart under 10 min. Individuel karakter.
- **Rapportstruktur (L10):** Introduction (kort, ca. 5 sætninger), Data, Modelling, Results, Discussion, Conclusion. Forklar *hvorfor* hvert valg og *hvorfor ikke* alternativerne. Forklar ikke, hvad modellerne er, og skriv ingen formler. Ingen kode i teksten. Figurer kun, hvis de bruges til en beslutning. Resultater i en **rigtig tabel** (én række pr. model, én kolonne pr. udvalgt og begrundet metrik), ikke et skærmbillede.
- **Godt projekt (L10):** konkret use case, begrundet data, mange modeller der er tunet og begrundet, grundig evaluering, kritisk refleksion og **sammenhæng mellem use case, data, model og evaluering**. Karakteren afhænger ikke af modellens præcision, men af at alt er gjort korrekt: "leave no stone unturned".
- **Fairness er obligatorisk:** kursusbeskrivelsen kræver "assess model fairness and perform appropriate mitigations". Coen (L10): "Don't just talk about them, show them and do something."
- **AI-erklæring (L1):** brug er tilladt, "provided you are completely honest and transparent about how you use it". Rapporten skal have en kort, ærlig AI-erklæring.

---

## 3. Projektet

**Én sætning:** Den 1. oktober hvert år forudsiger vi, hvilke af Amsterdams kvarterer (*buurten*) der bliver indbruds-hotspots i den kommende mørkesæson (oktober-marts), så Amsterdam Kommunes forebyggelsesteam (*team veiligheid*, kampagnen *Donkere Dagen Offensief*) kan målrette forebyggelse: belysning, låsetjek, nabohjælp og informationskampagner.

| | |
|---|---|
| **Bruger** | Amsterdam Kommunes forebyggelsesteam. **Ikke** politiet, ikke enkeltpersoner, ikke forsikringspræmier |
| **Target** | `hotspot` = 1, hvis kvarteret er i top 10 % af Amsterdams kvarterer målt på **registrerede boligindbrud pr. 1.000 boliger** i okt-mar |
| **Enhed** | Kvarter × sæson. Sæson navngives efter startåret: sæson 2015 = okt 2015 til mar 2016 |
| **Forudsigelse** | 1. oktober, med data til og med august |
| **Output** | Sandsynlighed pr. kvarter. Kommunen vælger top-k (ca. 10 %) i stedet for en 0,5-threshold |
| **Ressource** | Måles i **boliger**, ikke kvarterer: forebyggelsen (låsetjek, breve, rådgivning) koster pr. husstand (besluttet 27.11, target-spørgsmålet i B08) |
| **Nyttig når** | De udvalgte kvarterer fanger **flere indbrud pr. dækket bolig** end de simple regler (**sidste sæsons rate** og **sidste sæsons antal**), når **samme andel af boligerne** dækkes |
| **Kun Amsterdam** | Besluttet efter samtale med Coen (2,6 mio. rækker var for meget). Konsekvens: vi kan ikke påstå, at modellen virker i andre byer |
| **Klassifikation, ikke regression** | Kommunen skal *vælge* kvarterer, og det passer til sparse data. Coen spørger sandsynligvis "why not regression?". Gruppen skal have et svar |
| **Ingen clustering** | Coens feedback på projektforslaget |

### 3.1 Tidsopdeling (aldrig tilfældig)

| Del | Sæsoner (startår) | Brug |
|---|---|---|
| Kun til lag-features | 2012 | Første sæson; bruges kun som "sidste sæson" for 2013 |
| **Træning** | 2013-2020 | Træne modeller |
| **Validering** | 2021-2022 | Tune hyperparametre, vælge model, vælge tærskler |
| **Test** | 2023-2025 | **Røres kun én gang, til allersidst, efter gruppens godkendelse** |

Efter modelvalg: træn den valgte model på træning + validering og evaluer én gang på test.

---

## 4. Data

### 4.1 Indbrud (politiet/CBS, tabel 47022NED)
- API: `https://dataderden.cbs.nl/ODataFeed/OData/47022NED/TypedDataSet` (**ODataFeed**; ODataApi understøtter ikke `$skip`). Max 10.000 rækker pr. kald, så der hentes side for side (funktionen `download()` i notebook 00).
- Filter: `SoortMisdrijf eq '1.1.1 ' and substringof('BU0363', WijkenEnBuurten)` (kun Amsterdam). **Bemærk mellemrummet efter `1.1.1`.** `1.1.1` = boligindbrud inkl. forsøg.
- Kolonner: `WijkenEnBuurten` (fx `BU0363AA01`), `Perioden` (fx `2012MM01`), `GeregistreerdeMisdrijven_1` (antal), `SoortMisdrijf`, `ID`. I notebook 01 omdøbt til `buurt_code` og `burglaries`.
- Amsterdam (`BU0363`): 517 kvarterer × 177 måneder (jan 2012 - sep 2026) = 91.509 rækker, 0 manglende. Rådata gemt som `data/raw/47022NED_burglary_monthly_amsterdam.csv.gz` (data pr. 6.11.2026). Notebook 01 gemmer en version med år og måned i `data/processed/amsterdam_burglary_monthly.csv.gz`.
- **Hent ikke igen:** CBS reviderer tabellen. En ny hentning 27.11.2026 havde oktober 2026 med og 36 reviderede kvarter-måneder. Notebook 00 henter kun, hvis filen mangler.
- Landsfilen (14.730 kvarterer, 2.607.210 rækker) blev brugt i starten og er fjernet fra repoet ("Amsterdam fra start", 27.11.2026).
- Politiets data bruger **2025-kvartergrænser for alle år** (harmoniseret).

### 4.2 Kvarterkendetegn (CBS Kerncijfers wijken en buurten, KWB)
- **Hentes via API, ikke Excel.** Den gamle `data/raw/kwb2024.xlsx` er **ødelagt** (gemt som tekst, ca. 5,4 mio. erstatningstegn) og skal slettes.
- KWB 2024: tabel `85984NED`. KWB 2025: tabel `86165NED`. Hvert år har sin egen tabel. URL-mønster: `https://opendata.cbs.nl/ODataFeed/odata/<TABEL>/TypedDataSet`, filter `substringof('BU0363', WijkenEnBuurten)`.
- Gem en kopi i `data/raw/<TABEL>_kwb<år>_amsterdam.csv` (samme mønster som notebook 00: hent kun, hvis filen ikke findes). CBS reviderer tallene, så kopien sikrer, at begge i gruppen arbejder på de samme tal.
- Kolonnenavne er hollandske koder. Forklaring: CBS' PDF *"Toelichting variabelen kerncijfers wijken en buurten <år>"* (ligger i kursusmappen, se `CLAUDE.local.md`).
- Gemeente, wijk og buurt står i samme tabel. Skjulte værdier (privatliv, små kvarterer) står som tomme eller `.`.

### 4.3 Kendte fund fra notebook 01 (kun fakta)
- Amsterdam: indbrud topper i januar og december og er lavest i juni. Okt-mar = 55,2 % af alle indbrud 2012-2025 (hele landet ca. 58 %).
- Amsterdam: -74 % fra 2012 til 2025 (-43 % 2012-2019, -55 % 2019-2025).
- Meget sparse data: median pr. kvarter pr. sæson var 5 i 2012 og 1 fra 2020. 24 % af kvartererne havde 0 i 2012, op til ca. 40 % senere. 90-percentilen er ca. 4-5 i de senere år.
- **Bemærk:** notebook 01 viser også testsæsonerne i opsummeringer. Det er fint som beskrivelse, men **beslutninger må kun bygge på trænings- og valideringssæsoner.**

---

## 5. Status (pr. 27. november 2026)

| Iteration | Notebook | Status |
|---|---|---|
| 0 | Opsætning (repo, mapper, `.venv`) | Færdig. `.venv` skal muligvis oprettes igen i `Documents\GitHub\AML` |
| 1 | `notebooks/00_download_data.ipynb` | Færdig. Forklaret version: `expl/00_iteration_explained.ipynb` |
| 2 | `notebooks/01_explore_data.ipynb` | I gang. Mangler trin 4: hent KWB via API (cellen er givet til Habib), find boligkolonnen, tjek at de 517 politikoder findes i KWB |

**Notebook 00 og 01 er skrevet af gruppen. Ændr dem ikke uden at spørge.** Undtagelse: hvis Habib beder dig gøre trin 4 færdigt. Fra notebook 02 og frem må du skrive koden.

---

## 6. Plan for de næste iterationer

Følg kursets rækkefølge (som i øvelserne): data → features → modeller → evaluering → fairness. **Beslutningspunkter er markeret med B.**

### Iteration 2, afslutning (`01_explore_data.ipynb`, trin 4)
1. Hent KWB via API. Find kolonnerne for niveau, kode og antal boliger (`woningvoorraad` eller lignende).
2. Tjek kodematch: hvor mange af de 517 politikoder findes i KWB 2024 og i KWB 2025?
3. Vis fordelingen af antal boliger pr. kvarter (kun fakta).
- **B01: Hvilket KWB-år, og hvordan bruges det?** (se 7.2)
- **B02: Minimumsstørrelse for kvarterer** (antal boliger). Baseret på træningssæsoner.

### Iteration 3 (`02_build_dataset.ipynb`): kvarter × sæson-tabellen
1. Sæsontabel (okt-mar, startår-navngivning, som i notebook 01).
2. Target: indbrud pr. 1.000 boliger → top 10 % pr. sæson.
   - **B03: Hvordan håndteres ties** ved grænsen for top 10 %? Mange kvarterer kan have samme værdi.
3. Features (kun information kendt 1. oktober):
   - indbrud sidste sæson
   - gennemsnit af de seneste 3 sæsoner
   - indbrud apr-aug samme år
   - sidste sæsons hotspot-status
   - bydels-rate sidste sæson
   - Overvej relative features (rang eller percentil inden for sæsonen) pga. drift.
   - **B04: Hvilke features, og skal de være relative eller absolutte?**
4. Opdeling i train/val/test efter afsnit 3.1. Gem `data/processed/model_table.csv`.
5. Sanity-tjek: ingen feature bruger data efter 31. august i samme år, ingen dubletter, antal rækker pr. sæson.

### Iteration 4 (`03_models.ipynb`): baseline og modeller
1. **Baseline:** sidste sæsons top 10 % (og sidste sæsons rate som rangering til gain-kurven).
2. **Modeller:** logistisk regression, random forest og en boosting-model (fx `HistGradientBoostingClassifier` i sklearn, eller XGBoost hvis gruppen vil det: kræver installation). Evt. et simpelt beslutningstræ.
   - **B05: Hvilke modeller, og hvorfor ikke andre** (KNN, neurale net)?
3. **Første runde uden KWB-features, anden runde med** (ablation). Det afgør, om KWB er værd at bruge (jf. Zanger-Tishler, afsnit 7.4).
4. **Tuning:** `GridSearchCV` med en **tidsbaseret** opdeling (`PredefinedSplit` med valideringssæsonerne, eller `TimeSeriesSplit` over sæsoner). Skalering inde i en `Pipeline`. **Alle modeller tunes lige grundigt** (L10).
   - **B06: Hvilken metrik optimerer GridSearch** (fx `average_precision`)?
   - **B07: Hvilke hyperparametre og hvilke værdier** pr. model?
5. Ubalance: `class_weight='balanced'` som mulighed, og top-k i stedet for threshold.
6. Resultater **kun på validering**. Ingen test.

### Iteration 5 (`04_evaluation_fairness.ipynb`): evaluering, error analysis, fairness
1. **Metrikker:** cumulative gain-kurve (hovedmål, Coens anbefaling til ledere), andel af hotspots og andel af indbrud fanget i top-k, precision@k, PR-AUC. **Ikke accuracy.**
   - **B08: Endelige metrikker og begrundelse** (hvilken fejl er dyrest for kommunen, FN eller FP?)
2. Evt. **expected value** med antagede priser (Coen accepterer begrundede antagelser).
   - **B09: Laver vi expected value, og hvilke priser?**
3. **Error analysis (disaggregation):** resultater pr. stadsdeel, store vs. små kvarterer, gentagne vs. nye hotspots.
   - **B10: Hvilke grupper?**
4. **Fairness:** følsom egenskab på kvarterniveau (fx indkomst eller andel med migrationsbaggrund fra KWB). Mål: selection rate (demographic parity), recall pr. gruppe (equal opportunity), bounded group loss. Afbødning tilpasset top-k-rangering. Fit aldrig afbødning på testdata (øvelse 8 gør det, men vi må ikke).
   - **B11: Følsom egenskab, fairness-kriterium og afbødning.**
5. Feature importance (permutation og impurity, som i øvelse 8).
6. **Efter gruppens godkendelse:** træn den valgte model på træning + validering og kør test én gang. Vis drift: resultater pr. sæson.

### Iteration 6: samlet notebook og oprydning
- `notebooks/AML_group14_final.ipynb`: én notebook, der kører fra top til bund ("Run All"). Indeholder kun det, rapporten bruger.
- Tydelige variabelnavne (ikke `model1`, `outcome2`). Coen fortalte om grupper, der evaluerede den forkerte model pga. navne.
- Data hentes via API-links (eller indlæses fra de gemte kopier med link i markdown).
- Store figurer må ligge i notebooken. Konklusioner skal stå i rapporten.

---

## 7. Faldgruber, du skal holde øje med (fra forelæsninger og pensum)

### 7.1 Testdata og AI (L6, Luis)
Luis advarede: giver man en AI adgang til en mappe med testdata, kan den foreslå løsninger, der er "optimistiske" over for testdata. Derfor:
- Beregn **aldrig** metrikker, figurer eller statistik på testsæsonerne (2023-2025), før gruppen skriftligt har godkendt den endelige model.
- Brug ikke testsæsonerne til at vælge tærskler, features eller minimumsstørrelser.

### 7.2 Leakage (L2, L10, Kapoor & Narayanan 2023)
- **Temporal leakage (L3.1):** hver række skal se ud, som det man kunne vide 1. oktober i den sæson. Feature-vinduer slutter 31. august.
- **KWB-tidspunkt:** KWB for år *t* udgives først omkring aug-okt i år *t* og revideres senere. Bruger man KWB 2024 for alle sæsoner, får tidlige sæsoner (og testsæson 2023) fremtidsdata. Den rene regel er **sæson *t* bruger KWB *t*−1**. Men ældre KWB-år bruger ældre kvartergrænser (Amsterdam fik nye koder i 2022), mens politiets data bruger 2025-grænser, så de skal mappes. Det er B01. Indtil B01 er besluttet: byg modellerne uden KWB-features (se iteration 4, punkt 3).
- **Antal boliger** bruges til målet (rate pr. 1.000 boliger). Et forkert boligtal er en målefejl, især i nybyggeri som Noord og IJburg. Det skal nævnes som begrænsning.
- **Preprocessing (L1.2):** imputering og skalering fittes kun på træningsdata (brug `Pipeline`). Coen nævnte det som en hyppig fejl.
- **Samme kvarterer i train og test (L3.2):** acceptabelt, fordi påstanden handler om de samme kvarterer i fremtiden. Skal stå i rapporten.
- **Spatial (L3.3):** ingen påstande om andre byer.
- **Mistænkeligt gode resultater** (fx næsten perfekt) betyder, at der skal ledes efter leakage.

### 7.3 Cross-validation
Ingen almindelig K-fold og ingen `train_test_split` med shuffle (tidsdata, samme kvarter i mange sæsoner). Kopiér ikke `cross_val_score` på alle data fra øvelse 6 og 9.

### 7.4 Målet er en proxy (L2, Zanger-Tishler et al. 2024)
- Vi måler **anmeldte/registrerede** indbrud, ikke alle indbrud. Coens eget eksempel på et "ill-conceived target" er en kommune, der forudsiger kriminalitet ud fra anholdelser (predictive policing).
- Zanger-Tishler: når målet er en proxy, kan en feature gøre modellen bedre til at forudsige proxyen, men dårligere til det, man egentlig vil vide. Features, der påvirker *anmeldelse* (fx indkomst, ejerbolig/forsikring), skal overvejes i den sammenhæng.
- "Human in the loop" er ikke en løsning på bias (Coen, L9: anchoring bias).

### 7.5 Drift (L2)
Stort fald i indbrud og corona-sæsoner i træningsdata. Rapportér resultater pr. sæson og overvej relative features.

### 7.6 Fairness (L8)
"Fairness through unawareness" virker ikke. Slidet nævner selv, at etnicitet og religion kan hænge sammen med kvarter. Skadestyper: allocative, quality-of-service, representational (stigmatisering af kvarterer). Hollandsk kontekst: toeslagenaffaire.

### 7.7 Kausalitet (L9)
Skriv aldrig, at en feature "forårsager" indbrud. Feature importance er ikke en årsag. Brug "hænger sammen med" / "is associated with".

### 7.8 Kodetekniske detaljer
- **scikit-learn 1.9.1:** i `LogisticRegression` er `penalty` forældet (fra 1.8). Ifølge L6-slides: `l1_ratio=0` for L2, `l1_ratio=1` for L1, `C=np.inf` for ingen regularisering. Standard `C=1.0` er **allerede regulariseret**. Tjek dokumentationen for den installerede version, inden du bruger det. **Standardisér før regularisering.**
- **`confusion_matrix(y_true, y_pred)`:** rækker = faktisk, kolonner = forudsagt, sorteret [0, 1]. Øverst til venstre = TN. (Coen sagde det omvendt i L7. Slides viser faktisk som kolonner.)
- Positiv klasse = 1 = hotspot, konsekvent overalt.
- pandas 3.x: copy-on-write er standard. Brug `.copy()` og `.loc`.
- Python-miljø: projektets `.venv`, ikke global Python.

---

## 8. Kodestil

- **Små celler**, én idé pr. celle. Gruppen er erhvervsøkonomer, ikke programmører.
- **Alle Python-kommentarer på engelsk.** Kommentér hver linje, der ikke er triviel, så gruppen kan forklare den til eksamen.
- Markdown-overskrift før hvert trin: hvad og hvorfor (kort, engelsk i arbejdsnotebooks).
- Relative stier (`../data/raw/...`). Notebooks skal kunne køre fra top til bund.
- Brug kode fra kursets øvelser som stil-forbillede, så koden ligner det, Coen kender:
  - øvelse 2: pandas
  - øvelse 3-4: sklearn-modeller
  - øvelse 5-6: GridSearch, Pipeline, skalering
  - øvelse 8: fairlearn, feature importance
  - øvelse 9: DAG
- Undgå avancerede konstruktioner, hvis en simpel version findes.

---

## 9. Dokumentation

### 9.1 Forklarede notebooks (`expl/XX_iteration_explained.ipynb`)
Laves **når en iteration er 100 % færdig**. Samme kode (engelske kommentarer), men med grundige **danske** markdown-forklaringer før og efter hver celle:
- **Hvad** cellen gør, linje for linje ved funktioner og parametre
- **Hvorfor** (kobling til beslutningsnotat og kursus)
- **Hvad output betyder** (fakta)
- **Mulige eksamensspørgsmål** til sidst

Forklaringerne skal være **lige grundige hele vejen igennem** (ikke tynde mod slutningen). Meget enkelt sprog, gerne med små eksempler. Brug `expl/00_iteration_explained.ipynb` som forbillede for tone og niveau. Findings-felterne efterlades som pladsholdere, så gruppen udfylder dem (afsnit 1.2).

### 9.2 Projektlog (`docs/PROJEKTLOG.md`)
Ét afsnit pr. iteration med fast format: **Hvad gjorde vi → Hvorfor → Hvad fik vi ud af det → Problemer vi løste → Kobling til kurset → Næste skridt.** Du skriver et faktuelt udkast. Gruppen retter.

### 9.3 Beslutninger
`docs/beslutninger/BXX_*.md` (notater) og `docs/BESLUTNINGSLOG.md` (samlet liste). Rapportens begrundelser bygger på dem.

**`docs/BEGRUNDELSER.md`** samler alle beslutninger ét sted til gruppens begrundelser. Når en beslutning er truffet, tilføjer du et afsnit med samme opbygning som de eksisterende (beslutning, fakta, fravalgt, hjælpespørgsmål) og opdaterer status-tabellen øverst. Feltet "Vores begrundelse (egne ord)" skriver du **aldrig** i. Det udfylder kun gruppen.

### 9.4 Sprog og tone over for gruppen
- Forklar på dansk, meget enkelt og konkret.
- **Brug aldrig tankestreger (em dash) i tekst til Habib.**
- Giv færdige, brugbare resultater frem for lange forklaringer.
- Skelne tydeligt mellem terminalkommandoer (git) og notebook-kode (Python).

---

## 9b. Start og slut på en session (overlevering)

- **Start:** læs `CLAUDE.md` og `docs/STATUS.md`. Tjek med `git status` og `git log`, at du er på den branch, STATUS nævner.
- **Slut** (eller når brugerens tokens er ved at løbe ud): commit alt på den aktuelle branch (også halvfærdigt, med "WIP" i beskeden), opdater afsnit 1-4 i `docs/STATUS.md` (hvad er lavet, hvad mangler, hvilken beslutning venter), og push. Gruppen skifter mellem computere og konti, så det, der ikke er pushet, findes ikke for den anden.
- Hold `docs/STATUS.md` kort og aktuel. Afsnit 3 (åben diskussion) skrives fra beslutningsnotater og fra det, gruppen fortæller fra Cowork-chatten.

## 10. Git-arbejdsgang

- Arbejd på en **branch pr. iteration**: `claude/iteration-3-dataset`, `claude/iteration-4-models` osv. **Commit aldrig direkte til `main`.**
- Små commits med klare engelske beskeder, fx `02: build season table and target`.
- Når en iteration er færdig: push branchen og opret en pull request (eller bed Habib om at gøre det i GitHub Desktop). Gruppen gennemgår og merger.
- Slet eller overskriv aldrig filer i `data/raw/` uden at spørge. Undtagelse: den ødelagte `kwb2024.xlsx` må fjernes med `git rm`.
- Commit ikke `.venv/`, `CLAUDE.local.md`, kursusmateriale (slides, pensum, transskriberinger er ophavsretligt beskyttet) eller store mellemfiler.

---

## 11. Kursusmateriale: hvor finder du hvad

Stien står i `CLAUDE.local.md`. Inde i kursusmappen:

| Hvad | Hvor | Brug |
|---|---|---|
| **Forelæsningsnoter med alle pointer, fejl i transskriberinger og projektkonsekvenser** | `Claude outputs/FORELAESNINGSNOTER.md` | **Læs Del 0, 1, 3b og 4 først** |
| Projekt-brief, projektlog, instruktioner | `Claude outputs/PROJEKT_BRIEF.md`, `PROJEKTLOG.md`, `PROJEKT_INSTRUKTIONER.md` | Kontekst og hidtidige beslutninger (kan være ældre end SharePoint-versionen, så spørg ved tvivl) |
| Slides L1-L10 | `Not code/01-...pdf` til `10-...pdf` | Kursets terminologi |
| Transskriberinger | `Not code/Transskriberinger/` | Hvad Coen sagde mundtligt. **Rå tale-til-tekst med fejl.** Se rettelserne i FORELAESNINGSNOTER Del 2 |
| Pensum | `Not code/Source/` | Især Kapoor & Narayanan (leakage), Zanger-Tishler (label bias), Tanweer (kvalitativ tænkning), Hofman (prediction vs explanation), Rohrer (DAGs), fairness-bogen (`Introduction.pdf`, `Classification.pdf`). ISL og DSfB er store, så slå kun op |
| Øvelser med løsninger | Rodmappen: `03-...-answers.ipynb`, `05-...-answers.ipynb`, `08-...-answers.ipynb`, `06-exercise-overfitting.ipynb`, `09-exercise-causal-thinking.ipynb` | Kodestil og metoder |
| Kursusbeskrivelse | `Course description including examination rules.pdf` | Officielle krav |
| Projektforslag | `Project_proposal_AML.docx` | Coens feedback står ordret i PROJEKT_BRIEF afsnit 6 |

---

## 12. Tjekliste før aflevering (11. december kl. 12:00)

- [ ] Én samlet notebook (`AML_group14_final.ipynb`) kører fra top til bund uden fejl
- [ ] Kun kode, der bruges i rapporten. Tydelige variabelnavne
- [ ] Testsættet er brugt præcis én gang
- [ ] Alle modeller er tunet lige grundigt
- [ ] Fairness er målt **og** afbødet
- [ ] Alle findings og fortolkninger er skrevet af gruppen
- [ ] Datalink peger på CBS' tabeller (47022NED, KWB-tabellen)
- [ ] AI-erklæring i rapporten
- [ ] Spørgsmål til Coen er sendt senest 8. december
- [ ] **`CLAUDE.md`, `CLAUDE.local.md` og `docs/STATUS.md` er slettet, og sletningen er committed**
