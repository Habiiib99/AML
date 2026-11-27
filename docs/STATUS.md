# STATUS: hvor er vi nu? (overlevering mellem sessioner, computere og konti)

> Læs denne fil **først** i hver ny session, sammen med `CLAUDE.md`. Den, der slutter en session, opdaterer den, committer og pusher.
> Slet den før aflevering (ligesom `CLAUDE.md`).

**Sidst opdateret:** 27.11.2026, af Claude Code (efter oprydningen og B08-fakta).

---

## 1. Lige nu

- **Branch:** `claude/iteration-4-models` (pushet, ikke merget til `main`). Den bygger på `claude/iteration-3-dataset`, som bygger på `claude/iteration-2-kwb`. Pull requests for iteration 2 og 3 er måske ikke merget endnu. Tjek på GitHub.
- **Iteration 4** (`notebooks/03_models.ipynb`) er kørt. Resultater kun på træningsfolds og validering 2021-2022. **Ingen testresultater.**
- **Oprydning "Amsterdam fra start" er færdig:**
  - Notebook 00 henter kun Amsterdam (`data/raw/47022NED_burglary_monthly_amsterdam.csv.gz`). Filen er et udsnit af den gemte landsfil fra 6. november, fordi API'et i dag giver andre tal (oktober 2026 er kommet til, og CBS har revideret 36 kvarter-måneder).
  - Notebook 01 bygger på Amsterdam-filen. Okt-mar = 55,2 % af indbruddene i Amsterdam (ca. 58 % nationalt). Gruppens finding med landstal er erstattet af pladsholdere.
  - Landsfilen er fjernet med `git rm`.
  - `expl/00` og `expl/01` er bygget om og kørt uden fejl.
  - Notebooks 00-03 er kørt igen fra top til bund: **modeltabellen er identisk** (5.382 rækker), og **alle resultater i notebook 03 er uændrede**.
- **B08, ekstra fakta er færdige** (boliger dækket, indbrud pr. 1.000 dækkede boliger, gain-kurve med boliger på x-aksen). Står i `docs/beslutninger/B08_metrics_model.md` og i notebook 03.
- **Venter på gruppen: B08 del 1 (metrikker) og del 3 (model)**, efter target-spørgsmålet (afsnit 3). Del 2 er besluttet: **R1, uden KWB-features**.

## 2. Næste skridt

1. Gruppen beslutter target-spørgsmålet (afsnit 3) med Cowork-Claude, med de nye boligtal. Derefter B08 del 1 og 3.
2. Iteration 4 afsluttes: forklaret notebook `expl/03_iteration_explained.ipynb` er lavet (kørt uden fejl, samme resultater som notebook 03). Den slutter ved stoppet før B08 del 1 og 3 og skal udvides, når B08 er besluttet. Log-udkast for iteration 4 mangler.
3. Iteration 5: `04_evaluation_fairness.ipynb` (B09-B11, error analysis, fairness, den ene testkørsel efter gruppens godkendelse).
4. Iteration 6: `AML_group14_final.ipynb`.
5. Rapporten skrives parallelt.
6. Lille ting: `CLAUDE.md` afsnit 4.1 og 4.3 nævner stadig landsfilen og "okt-mar ≈ 58 %". Bør rettes til Amsterdam-filen og 55,2 %.

## 3. Åben diskussion: target og use case passer ikke sammen (B08)

**Problemet:** Target er **rate** (risiko pr. bolig), men succesmålet i use casen var "fang en større **andel af indbruddene**" (antal).

**Fakta på validering 2021-2022** (gennemsnit, de 414 kvarterer har 473.497 boliger):

| 41 kvarterer valgt af | Andel af indbrud | Andel af boliger dækket | Indbrud pr. 1.000 dækkede boliger |
|---|---|---|---|
| Rate-baseline (sidste sæsons top 41 på rate) | 9,0 % | 5,4 % | 3,11 |
| Antal-regel (sidste sæsons 41 med flest indbrud) | 19,9 % | 15,9 % | 2,32 |
| Modellerne R1 (4 stk.) | 8,8-10,4 % | 3,8-5,0 % | 3,88-4,25 |
| Perfekt model for rate-target (ikke mulig) | 20,0 % | 5,3 % | 6,99 |
| De 41 med flest indbrud (øvre grænse, ikke mulig) | 32,6 % | 16,0 % | 3,78 |

**Når der dækkes lige mange boliger** (gain-kurve med boliger på x-aksen):

| Andel af boliger dækket | Antal-regel | Rate-baseline | Modellerne R1 |
|---|---|---|---|
| 5 % | 6,0 % af indbruddene | 8,0 % | 10,4-11,1 % |
| 10 % | 12,6 % | 15,8 % | 17,1-18,4 % |
| 20 % | 25,5 % | 27,5 % | 29,0-30,6 % |

- Antal-reglen fanger flest indbrud i alt, fordi den dækker ca. 3 gange så mange boliger.
- Pr. dækket bolig fanger alle 4 modeller flere indbrud end begge baselines.

**Nøglespørgsmålet:** Koster kommunens forebyggelse **pr. husstand** (låsetjek, breve) eller **pr. kvarter** (fast kampagne, belysning)? Dvs. er ressourcen "41 kvarterer" eller "et antal boliger"?

**Tre veje:**
1. **Behold target, ret succesmålet:** use case = "beskyt husstandene med højest risiko". Mål effektivitet som indbrud fanget pr. 1.000 dækkede boliger eller gain pr. andel boliger. Lille arbejde.
2. **Skift target til antal:** hotspot = de 41 med flest indbrud. Notebook 02-03 køres igen.
3. **Behold alt, beskriv det som begrænsning:** svagest.

**Fælde:** target må ikke skiftes, *fordi* resultaterne ser dårlige ud. Kun fordi det ikke passer til use casen. Testdata er ikke rørt.
**Cowork-Claudes råd (fra før boligtallene):** se først tallene for indbrud pr. dækket bolig. Er modellerne klart bedre end antal-reglen dér, er vej 1 stærk. Ellers er vej 2 den ærlige løsning. Tallene står nu ovenfor. Vurderingen er gruppens.

## 4. Gruppens udestående

- **B08 del 1 og 3** (efter target-spørgsmålet).
- **Begrundelser med egne ord** mangler for B01-B08 (del 2) i `docs/BEGRUNDELSER.md` (og i notaterne).
- **Findings med egne ord** mangler i notebooks og forklarede notebooks (pladsholdere), også den nye i notebook 01 om okt-mar for Amsterdam.
- Projektloggen (`docs/PROJEKTLOG.md`) er udkast: iteration 2, 3 og oprydningen skal godkendes.
- Pull requests for iteration 2, 3 og 4 skal merges.
- Spørgsmål til Coen skal sendes **senest 8. december** (bl.a. én eller flere notebooks i afleveringen).
- Kenneth skal være collaborator på `Habiiib99/AML`.

## 5. Sådan starter du på en anden computer eller konto

**Claude Code (fx på Kenneths computer):**
1. Klon repoet, eller `git pull` hvis det allerede findes. Skift til den branch, der står i afsnit 1.
2. Læg kursusmappen fra Teams/SharePoint på computeren (slides, `Not code/Source`, `Not code/Transskriberinger`, `Claude outputs/FORELAESNINGSNOTER.md`).
3. Lav `CLAUDE.local.md` i repoets rod med dit navn og stien til kursusmappen. Den er i `.gitignore`.
4. Start Claude Code i repo-mappen, giv den adgang til kursusmappen, og skriv: *"Læs CLAUDE.md og docs/STATUS.md. Opret .venv hvis den mangler, og fortsæt med næste skridt. Stop ved næste beslutning."*

**Cowork / claude.ai-chat (sparring) på en ny konto:**
1. Link repo-mappen og kursusmappen til chatten, eller upload: `CLAUDE.md`, `docs/STATUS.md`, `docs/BESLUTNINGSLOG.md`, `docs/BEGRUNDELSER.md`, det seneste beslutningsnotat og `FORELAESNINGSNOTER.md`.
2. Skriv: *"Du er sparringspartner på vores AML-eksamensprojekt. Læs CLAUDE.md (afsnit 1 om arbejdsdeling) og STATUS.md. Claude Code koder, vi beslutter. Hjælp os med at forstå beslutningsnotaterne, sæt scenarier og konsekvenser op, og forklar meget enkelt på dansk uden tankestreger."*

## 6. Regel for at afslutte en session

Før en session slutter (eller tokens løber ud):
1. Commit alt på den aktuelle branch (også halvfærdigt, med "WIP" i beskeden).
2. Opdater afsnit 1-4 i denne fil: hvad er lavet, hvad mangler, hvilken beslutning venter.
3. Push.

Ting, der kun ligger på én computer, findes ikke for den anden.
