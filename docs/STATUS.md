# STATUS: hvor er vi nu? (overlevering mellem sessioner, computere og konti)

> Læs denne fil **først** i hver ny session, sammen med `CLAUDE.md`. Den, der slutter en session, opdaterer den, committer og pusher.
> Slet den før aflevering (ligesom `CLAUDE.md`).

**Sidst opdateret:** 27.11.2026, af Claude Code (B09 og B10 bygget på validering, B11-notat klar).

---

## 1. Lige nu

- **Branch:** `claude/iteration-5-evaluation` (pushet, ikke merget). Den bygger på `claude/iteration-4-models` → `claude/iteration-3-dataset` → `claude/iteration-2-kwb`. Pull requests for iteration 2-4 er måske ikke merget endnu.
- **B09 og B10 er besluttet og bygget** i `notebooks/04_evaluation_fairness.ipynb` (kun validering 2021-2022):
  - **Expected value (B09):** ved 10 % af boligerne fanger modellen 23,1 flere indbrud end rate-reglen og 50,8 flere end antal-reglen pr. sæson. Det svarer til ca. 3.500-32.000 euro (rate) og 7.600-70.000 euro (antal) pr. sæson, afhængigt af effekt (10 % / 26 %) og pris (1.500 / 5.300 euro). Break-even: 0,51-4,70 euro pr. husstand.
  - **Error analysis (B10):** modellen finder 67 % af hotspots i små kvarterer (100-499 boliger), men kun 19 % i store (1000+). Nye hotspots: modellen 39 %, rate-reglen 14 %. Gentagne: modellen 88 %, rate-reglen 100 %.
- **Venter på gruppen: B11** (fairness, `docs/beslutninger/B11_fairness.md`). Største skævhed: herkomst. Modellen finder 58 % af hotspots i kvarterer med lav andel med herkomst uden for Europa og 31 % i kvarterer med høj andel. Mønsteret i base rates er vendt mellem træning og validering (drift).
- **Ingen testresultater.**

## 2. Næste skridt

1. Gruppen beslutter B11 med Cowork-Claude.
2. Iteration 5 fortsætter: fairness-måling og afbødning efter B11 (fittet på validering, aldrig på test), feature importance, og derefter **den ene testkørsel** efter gruppens godkendelse (logistisk regression R1 og de to regler, resultater pr. sæson og pr. B10-gruppe).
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

- **B11** skal besluttes.
- **Begrundelser med egne ord** mangler for B01-B10 i `docs/BEGRUNDELSER.md` (og i notaterne).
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
