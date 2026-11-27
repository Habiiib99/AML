# B11: Fairness: følsom egenskab, kriterium og afbødning
**Iteration / notebook:** Iteration 5, `notebooks/04_evaluation_fairness.ipynb`, trin 6

**Hvorfor skal der vælges nu:** Kursusbeskrivelsen kræver "assess model fairness and perform appropriate mitigations", og Coen (L10) siger: "Don't just talk about them, show them and do something." Vi skal vælge (1) hvilken gruppe-egenskab vi måler fairness på, (2) hvilket kriterium vi måler, og (3) hvordan vi afbøder en skævhed. Det skal ligge fast før testkørslen, og afbødningen må kun fittes på trænings- eller valideringsdata (CLAUDE.md iteration 5 punkt 4).

**Grundlag:** Den endelige model (logistisk regression R1, B08). Udvælgelse: kvartererne tages efter score, så længe de dækker højst **10 % af boligerne** (B08, B10). Kun træning (2013-2020) og validering (2021-2022). Ingen test.

**Hvad er "en fordel" her?** At blive udvalgt betyder, at kommunen sender forebyggelse (låsetjek, breve, rådgivning). Det er en **fordel** for beboerne (allocative harm, hvis man overses). Men en liste over "indbruds-hotspots" kan også **stigmatisere** et kvarter (representational harm, L8). Begge retninger skal nævnes.

---

## Fakta fra data

### Mulige følsomme egenskaber (KWB 2023, kvarterniveau)
| Egenskab | Kolonne | CBS' definition (kort) | Mangler (414) | Median (min-max) |
|---|---|---|---|---|
| Indkomst | `GemiddeldInkomenPerInwoner_81` | Gennemsnitlig personlig indkomst pr. person i private husstande (x 1.000 euro) | 1 | 39,1 (17,3-105,4) |
| Lav indkomst | `k_40PersonenMetLaagsteInkomen_82` | Andel personer blandt landets 40 % med lavest personlig indkomst (%) | 0 | 37,1 % (8,0-78,7) |
| Herkomst uden for Europa | `BuitenEuropa_19` / `AantalInwoners_5` | Andel indbyggere med herkomst uden for Europa (CBS' herkomst-inddeling, født i eller uden for Holland) | 0 | 34 % (6-88) |
| Stadsdeel | første bogstav i wijk-koden | Bydel (8 stk.) | 0 | |

- Indkomst og herkomst følges ad: Spearman -0,71 mellem gennemsnitlig indkomst og andel uden for Europa. Af de 139 kvarterer med lavest indkomst har 111 også den højeste andel uden for Europa.
- I notebooken er indkomst og herkomst delt i **3 lige store grupper (tertiler)** á ca. 138 kvarterer. Det er et lille teknisk valg til fakta. Den endelige opdeling er en del af B11.

### Andel hotspots pr. gruppe (base rate)
| Gruppe | Træning 2013-2020 | Validering 2021-2022 |
|---|---|---|
| Lav indkomst | 15,2 % | 7,6 % |
| Mellem indkomst | 6,7 % | 8,5 % |
| Høj indkomst | 7,1 % | 9,8 % |
| Lav andel uden for Europa | 9,0 % | 13,8 % |
| Mellem | 6,2 % | 6,9 % |
| Høj andel uden for Europa | 13,9 % | 5,8 % |

- **Mønsteret er vendt mellem træning og validering.** I træning var hotspots hyppigst i kvarterer med lav indkomst og høj andel uden for Europa. I validering er det omvendt. Det er drift (L2), og det betyder, at en model, der har lært af 2013-2020, kan ramme skævt i senere sæsoner.

### Den endelige model og reglerne pr. gruppe (validering, 10 % af boligerne)
**Selection rate** = andel af gruppens kvarter-sæsoner, der udvælges. **TPR (recall)** = andel af gruppens hotspots, der udvælges. **Boliger dækket** = andel af gruppens boliger, der dækkes.

| Gruppe | Hotspots (val.) | Model: selection rate | Model: TPR | Model: boliger dækket | Rate-regel: TPR | Antal-regel: TPR |
|---|---|---|---|---|---|---|
| Lav indkomst | 21 | 0,162 | 0,476 | 9,7 % | 0,333 | 0,143 |
| Mellem indkomst | 23 | 0,165 | 0,609 | 7,7 % | 0,348 | 0,087 |
| Høj indkomst | 27 | 0,225 | 0,481 | 12,6 % | 0,333 | 0,037 |
| Lav andel uden for Europa | 38 | 0,308 | **0,579** | 16,1 % | 0,395 | 0,079 |
| Mellem | 19 | 0,123 | 0,526 | 6,4 % | 0,211 | 0,053 |
| Høj andel uden for Europa | 16 | 0,120 | **0,312** | 8,6 % | 0,375 | 0,125 |

**Største forskel mellem grupper** (højeste minus laveste):

| Egenskab | Metode | Selection rate | TPR | Boliger dækket |
|---|---|---|---|---|
| Indkomst | Model | 0,063 | 0,133 | 4,8 pp |
| Indkomst | Rate-regel | 0,045 | 0,014 | 6,0 pp |
| Herkomst | Model | **0,188** | **0,266** | 9,7 pp |
| Herkomst | Rate-regel | 0,094 | 0,184 | 5,2 pp |
| Stadsdeel | Model | 0,402 | 0,727 | 23,8 pp |
| Stadsdeel | Rate-regel | 0,271 | 0,394 | 24,6 pp |

- **Herkomst:** modellen finder 58 % af hotspots i kvarterer med lav andel uden for Europa, men kun 31 % i kvarterer med høj andel. Forskellen (0,27) er større end for rate-reglen (0,18).
- **Indkomst:** TPR ligger tæt (0,48-0,61). Modellen dækker lidt flere boliger i kvarterer med høj indkomst (12,6 % mod 9,7 %).
- **Stadsdeel:** meget store forskelle, men med 3-17 hotspots pr. stadsdeel (fx S og M har 3) er tallene meget usikre.
- **Usikkerhed:** 16-38 hotspots pr. tertil i validering. 1 hotspot mere eller mindre i gruppen "høj andel uden for Europa" ændrer TPR med ca. 0,06.

---

## Del 1: Hvilken følsom egenskab?

| | A: Herkomst (andel uden for Europa, tertiler) | B: Indkomst (gennemsnitlig indkomst, tertiler) | C: Stadsdeel | D: Både herkomst og indkomst |
|---|---|---|---|---|
| **Hvad det betyder i praksis** | Fairness måles mellem kvarterer med lav, mellem og høj andel med herkomst uden for Europa | Mellem kvarterer med lav, mellem og høj indkomst | Mellem de 8 bydele | To analyser side om side. Afbødning på én af dem |
| **Fordele** | Den største skævhed i data. Slidet (L8) nævner, at etnicitet kan hænge sammen med kvarter. Hollandsk kontekst: toeslagenaffaire | Mindre følsom at bruge. Hænger sammen med anmeldelse (forsikring, Zanger-Tishler) | Let at forklare for kommunen | Viser, om skævheden handler om indkomst eller herkomst (de følges ad, -0,71) |
| **Ulemper og risici** | Følsomme data om herkomst. Gruppe-niveau, ikke personer, men kan stadig stigmatisere | Mindre skævhed at afbøde | For få hotspots pr. gruppe (3-17). Stadsdel er ikke en beskyttet egenskab i sig selv | Mere arbejde. Mange små tal |
| **Kobling til kurset** | L8 (fairness through unawareness virker ikke, representational harm) | L8, Zanger-Tishler | L7 | L8, L9 (DAG til at vælge) |

## Del 2: Hvilket fairness-kriterium?

| | A: Selection rate (demographic parity) | B: TPR / recall pr. gruppe (equal opportunity) | C: Bounded group loss | D: Andel af gruppens indbrud fanget pr. dækket bolig |
|---|---|---|---|---|
| **Hvad det betyder i praksis** | Alle grupper skal have samme andel af kvartererne (eller boligerne) udvalgt | Alle grupper skal have samme andel af deres **hotspots** fundet | Fejlen (fx log loss) i hver gruppe skal være under en grænse | Variant af B i vores enhed: samme andel af gruppens indbrud dækket for samme ressource |
| **Fordele** | Enkel. Ingen gruppe får mindre forebyggelse | Passer til use casen: hjælp dér, hvor risikoen er. Ingen gruppes hotspots bliver overset mere end andres | Beskytter den gruppe, modellen er dårligst til | Passer direkte til B08 (ressource i boliger) |
| **Ulemper og risici** | Ignorerer, at risikoen er forskellig. Ville sende forebyggelse væk fra hotspots | Bygger på target (registrerede indbrud), som selv kan være skævt (proxy, L2) | Svær at forklare for kommunen. I fairlearn mest lavet til regression | Ikke et standardmål i fairlearn. Skal forklares |
| **Kobling til kurset** | L8, øvelse 8 (`selection_rate`, `demographic_parity_difference`) | L8, øvelse 8 (`true_positive_rate`, equal opportunity) | L8 (slides) | L8 + B08 |

## Del 3: Hvordan afbøder vi?

Vores udvælgelse er en **rangering med et budget i boliger**, ikke en fast threshold på 0,5. Det passer ikke direkte til værktøjerne i øvelse 8.

| | A: Gruppe-kvoter i budgettet (post-processing) | B: `ThresholdOptimizer` (fairlearn, som øvelse 8) | C: `ExponentiatedGradient` (in-processing, fairlearn) |
|---|---|---|---|
| **Hvad det betyder i praksis** | Budgettet (10 % af boligerne) fordeles mellem grupperne, så kriteriet (fx TPR) bliver ens. Inden for hver gruppe rangeres efter modellens score. Kvoterne fittes på **validering** og bruges uændret på test | Én threshold pr. gruppe, fittet på **validering** (aldrig på test, som øvelse 8 gør). Giver 0/1 i stedet for en rangering | Logistisk regression trænes igen på 2013-2020 med en fairness-betingelse (fx equal opportunity). Rangeringen efter boliger bruges som før |
| **Fordele** | Passer til vores rangering og boligbudget. Gennemsigtig og let at forklare for kommunen | Kendt fra øvelse 8. Standardværktøj | Modellen selv bliver mere fair. Rangeringen bevares |
| **Ulemper og risici** | Egen kode (få linjer). Kvoter fittet på kun 2 sæsoner | Tager ikke højde for boligbudgettet. Kan give tilfældige (randomiserede) beslutninger. Svær at koble til gain-kurven | Giver en tilfældig blanding af modeller. Mest kompliceret. Ny tuning |
| **Konsekvens for resten af projektet** | Hovedmålet vises før og efter afbødning (pris i fanget indbrud) | Som A, men på et andet beslutningsformat | Som A + ekstra træning |
| **Kobling til kurset** | L8 (post-processing) | Øvelse 8, L8 | L8 (in-processing) |

**Uanset valget:** vis hovedmålet (indbrud ved 10 % af boligerne) **før og efter** afbødning, så prisen for fairness er synlig. Fit aldrig noget på test.

## Hvad Coen kunne spørge om til eksamen
1. "Hvorfor valgte I netop denne følsomme egenskab, og hvorfor er fairness through unawareness ikke nok?" (L8)
2. "Hvorfor equal opportunity og ikke demographic parity i jeres use case?"
3. "Hvad kostede afbødningen i fangede indbrud, og var det det værd?"

## Teknisk vurdering
- **Del 1:** A (herkomst) har den største skævhed i data, og den er den mest relevante i hollandsk kontekst. Indkomst følger herkomst tæt (-0,71), så den kan vises ved siden af som kontrol. Stadsdeel giver for små grupper.
- **Del 2:** B (TPR pr. gruppe) passer bedst til en use case, hvor udvælgelse er en fordel, der skal gå til dem med høj risiko. Demographic parity ville flytte forebyggelse væk fra hotspots. D er en god formidling af B i vores enhed (boliger).
- **Del 3:** A (kvoter i boligbudgettet) passer bedst til vores rangering og er lettest at forklare. B er tættest på øvelse 8, men passer dårligt til et budget i boliger.
- **Usikkerhed:** grupperne har 16-38 hotspots i validering, og mønsteret er vendt mellem træning og validering (drift). Skævheden kan delvist være tilfældig. Det skal stå i diskussionen.
- **Valget er gruppens.**

**Gruppens beslutning:** (27.11.2026)
- **Del 1 (egenskab):** **herkomst** (andel med herkomst uden for Europa, tertiler) er den følsomme egenskab. **Indkomst** (tertiler) vises ved siden af som kontrol, men afbødes ikke. **Stadsdeel bruges ikke** i fairness.
- **Del 2 (kriterium):** **TPR pr. gruppe (equal opportunity)**, formidlet som andel af gruppens **hotspots** og **indbrud** fanget ved 10 % af boligerne. **Antal vises altid ved siden af andelen** (fx "5 af 16").
- **Del 3 (afbødning):** **A, gruppe-kvoter i boligbudgettet**, fittet **kun på validering** og brugt **uændret på test**. Hovedmålet vises før og efter afbødning.

**Fravalgt / forbehold:**
- Kvoter efter herkomst i en kommunal fordelingsregel er **juridisk og etisk følsomt** (toeslagenaffaire, og Selbsts formalism- og solutionism-fælder: at et teknisk fairness-mål kan erstatte den politiske og juridiske vurdering, og at en teknisk løsning tages for en løsning på et socialt problem).
- Kvoterne bygger på **2 sæsoner med få hotspots** (16-38 pr. gruppe) og et **vendt mønster** mellem træning og validering (drift). De kan derfor være tilfældige og virke anderledes på test.

**Begrundelse med egne ord:** _(udfyldes af gruppen)_
