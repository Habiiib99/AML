# STATUS: hvor er vi nu? (overlevering mellem sessioner, computere og konti)

> Læs denne fil **først** i hver ny session, sammen med `CLAUDE.md`. Den, der slutter en session, opdaterer den, committer og pusher.
> Slet den før aflevering (ligesom `CLAUDE.md`).

**Sidst opdateret:** 27.11.2026, af Claude Code (iteration 5 startet, B09+B10-notat klar).

---

## 1. Lige nu

- **Branch:** `claude/iteration-5-evaluation` (ny, pushet, ikke merget). Den bygger på `claude/iteration-4-models` → `claude/iteration-3-dataset` → `claude/iteration-2-kwb`. Pull requests for iteration 2-4 er måske ikke merget endnu. Tjek på GitHub.
- **Iteration 4 er færdig** (på `claude/iteration-4-models`): notebook 03, `expl/03` (Kenneths version udvidet med trin 10 om B08) og log-udkast.
- **Iteration 5 er startet:** `notebooks/04_evaluation_fairness.ipynb` træner den endelige model (logistisk regression R1) igen og giver samme validerings-AP som i notebook 03 (0,273). Derefter fakta til B09 og B10. **Ingen testresultater.**
- **Venter på gruppen: B09 + B10** (`docs/beslutninger/B09_B10_expected_value_groups.md`).
  - B09: expected value. Med effekt 26 % og 1.500-6.600 euro pr. indbrud betaler forebyggelsen sig kun ved ca. 1-7 euro pr. husstand. Forskellen mellem model og regler afhænger ikke af prisen pr. husstand.
  - B10: grupper. Validering har kun 73 hotspots (3-17 pr. stadsdeel).

## 2. Næste skridt

1. Gruppen beslutter B09 og B10 med Cowork-Claude.
2. Iteration 5 fortsætter: expected value og error analysis efter B09/B10, derefter B11 (fairness), feature importance og den ene testkørsel efter gruppens godkendelse.
3. Iteration 6: `AML_group14_final.ipynb`.
4. Rapporten skrives parallelt.

## 3. Besluttet: target, use case og model (B08, 27.11)

- **Use case:** target (rate pr. 1.000 boliger, top 41, B03) beholdes. Kommunens **ressource måles i boliger**, ikke kvarterer, fordi forebyggelsen (låsetjek, breve, rådgivning) koster pr. husstand.
- **Nyttig når:** de udvalgte kvarterer fanger **flere indbrud pr. dækket bolig** end de simple regler (sidste sæsons rate og sidste sæsons antal), når **samme andel af boligerne** dækkes.
- **Hovedmål:** gain-kurve med andel af boliger på x-aksen, rapporteret ved 10 % (plus 5 % og 20 %), og indbrud fanget pr. 1.000 dækkede boliger. **Støttemål:** AP, precision@41, andel af hotspots fanget.
- **Model:** logistisk regression R1 (uden KWB). Nummer to: random forest R1. Beslutningstræet fravalgt (mange ens sandsynligheder).
- **Test** køres kun på logistisk regression R1 og de to regler (rate og antal).

**Fakta på validering 2021-2022:**

| Andel af boliger dækket | Antal-regel | Rate-regel | Logistisk regression R1 |
|---|---|---|---|
| 5 % | 6,0 % af indbruddene | 8,0 % | 10,4 % |
| 10 % | 12,6 % | 15,8 % | 18,3 % |
| 20 % | 25,5 % | 27,5 % | 29,7 % |

Indbrud pr. 1.000 dækkede boliger (top 41): logistisk regression 4,22, rate-regel 3,11, antal-regel 2,32.

## 4. Gruppens udestående

- **B09 + B10** skal besluttes.
- **Begrundelser med egne ord** mangler for B01-B08 i `docs/BEGRUNDELSER.md` (og i notaterne).
- **Findings med egne ord** mangler i notebooks og forklarede notebooks (pladsholdere).
- Projektloggen (`docs/PROJEKTLOG.md`) er udkast: iteration 2, 3, 4 og oprydningen skal godkendes.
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
