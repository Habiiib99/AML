# STATUS: hvor er vi nu? (overlevering mellem sessioner, computere og konti)

> Læs denne fil **først** i hver ny session, sammen med `CLAUDE.md`. Den, der slutter en session, opdaterer den, committer og pusher.
> Slet den før aflevering (ligesom `CLAUDE.md`).

**Sidst opdateret:** 10.12.2026, af Claude Code (Del A: "captured" → "covered"; Del B: forklarede notebooks uddybet).

---

## 1. Lige nu

- **Aktuel branch:** `claude/expl-rewrite` (lavet ud fra `claude/iteration-6-final`, pushet, ikke merget). Omskrivning af de forklarede notebooks, så de har samme kvalitet som expl/00 og expl/01: "Hvor er vi i historien", ordliste før trinnene, gennemgående eksempel-kvarter (`BU0363FD03`), "Gentaget fra notebook 01", beslutningsafsnit med spørgsmål, muligheder og fakta, og "Det tager vi med videre" efter hvert trin. Koden er uændret (kun nye eksempel-celler, der viser kvarteret).
  - **expl/02 er godkendt af Habib (09.12).**
  - **expl/03 er godkendt af Habib (09.12).** Omskrevet (09.12). Samme opbygning som expl/02: historie, ordliste, "tre ting, der let blandes sammen", eksempel-kvarteret `BU0363FD03` i validering (2021: overset af både baseline og model efter 0 indbrud i corona-sæsonen; 2022: valgt forkert af baselinen, ikke af modellen), og beslutningsafsnit for B05, B06/B07 og B08 med spørgsmål, muligheder, fakta og gruppens beslutning. Al kode er uændret; der er kun nye eksempel-celler.
  - **expl/04 er omskrevet (09.12) og venter på, at Habib læser den.** Samme opbygning med beslutningsafsnit for B09, B10, B11 og B12. Eksempel-kvarteret vises kun i validering (2021: overset nyt hotspot af alle metoder, også med kvoter; 2022: plads 51, ikke i top 41, men valgt forkert inden for 10 % af boligerne). Testen er **ikke** kørt igen: trin 1-8 er kørt i en kopi, der stopper før trin 9, og trin 9-outputs er kopieret fra notebook 04. Alle 46 oprindelige kodeceller giver samme output som før.
  - **Tilføjelser (09.12), venter på gennemlæsning:** alle 20 felter "Observationer / Finding / Hvad betyder det" i expl/01-04 er udfyldt med udkast mærket *"Udkast (AI), skal omskrives med egne ord"* (expl/02 trin 3: Habibs egen tekst, mærket "Udkast (Habib)"). **Gruppen skal omskrive alle udkast med egne ord.** Ingen udkast i final notebook, BEGRUNDELSER eller "Begrundelse med egne ord". expl/02 har også fået: B03 forklaret i almindelige ord, en tabel over alle 10 overvejede features, et eksempel på distrikt-raten (`BU0363SE04`, 139 boliger) og en navnetabel hollandsk → engelsk.
  - **expl/05_overblik er omskrevet (09.12) og venter på, at Habib læser den.** Ingen kode. Historie, spørgsmål, rød tråd med Hvorfor-kolonne, ordliste med henvisninger, "ting der let blandes sammen", eksempel-kvarteret `BU0363FD03` gennem hele projektet, beslutninger med fravalg, tallene på én side (validering og test, kun fakta), begrænsninger, forslag til præsentationens rækkefølge og samlede eksamensspørgsmål.
  - Når alle expl-notebooks er godkendt: gruppen merger `claude/expl-rewrite` (PR i GitHub).
- **Branch for iteration 6:** `claude/iteration-6-final` (pushet, ikke merget). Lavet ud fra `claude/iteration-5-evaluation`, fordi iteration 2-5 ikke er merget til `main` endnu.
- **`notebooks/AML_group14_final.ipynb`** er lavet: én notebook, 93 celler, kører fra top til bund på ca. 5 minutter. Den indeholder data, target, features, baselines, de 4 tunede modeller (runde 1), ablationen (runde 2 med KWB), den endelige model, kvoterne og testkørslen med error analysis, fairness og feature importance.
  - Modeltabellen bygget fra rådata er identisk med den gemte.
  - Alle testtabeller er identiske med `fd18727`, undtagen feature importance-tabellen, hvor koefficienter og importance afviger med højst 0,0002 (`saga` uden `random_state`, varierer fra kørsel til kørsel).
- **Tillæg (09.12):** "Appendix: Supporting facts cited in the report" sidst i den samlede notebook (nu 106 celler, ca. 6 minutter). Måned/kvartal/sæson, B01-robusthedstest, B02, B03 og B08-referencepunkter, beregnet kun på træning og validering. Testtabellerne er uændrede.
- **Rettelser (09.12, anden runde):**
  - `expl/01`: "ca. 58 %" er nu tydeligt markeret som et **nationalt** tal. Ny celle beregner Amsterdams andel i okt-mar for træningssæsonerne 2013-2020 (april 2013 til marts 2021): **53,0 %** (pr. sæsonår 44,9-56,6 %).
  - Samlet notebook: pladsholdercelle efter sæsontabellen (A3), hvor gruppen skriver, hvorfor sæson og ikke måned eller kvartal (henviser til Appendix 1).
  - Samlet notebook: **Appendix 7**, andel af hotspots pr. størrelsesgruppe (kvartiler af boliger og B10-grupperne), kun træningssæsonerne 2013-2020. Fx kvartil 1 (109-594 boliger): 17,8 % af rækkerne er hotspots, kvartil 4 (1.569-3.410 boliger): 4,7 %.
  - Samlet notebook: `buurt_code` er omdøbt til `neighbourhood_code`. Kørt fra top til bund uden fejl (110 celler, ca. 6 minutter). Alle validerings- og testtabeller er identiske med kørslen før omdøbningen. Forskelle kun i: kolonnebredde i viste `head()`-tabeller, tidsforbrug ved tuning, feature importance (højst 0,0001, saga-støj) og gain-plottet (41 pixels, samme støj som mellem tidligere kørsler).
- **Hollandsk → engelsk (09.12, tredje runde):** alle hollandske navne er oversat til engelsk **i notebook 01, trin 2**, lige efter indlæsningen af rådata (dictionary `DUTCH_TO_ENGLISH`). KWB-kolonner oversættes dér, hvor de læses ind (`clean_kwb`, notebook 03 og 04). Kun filerne i `data/raw/` og notebook 00 har stadig hollandske navne (rådata, gemt som hentet).
  - Nye navne: `neighbourhood_code`, `period`, `crime_type`, `district` (wijk), `borough` (stadsdeel), `district_lag1_rate(_pct)`, `borough_lag1_rate`, `avg_income_per_resident`, `share_lowest_40pct_income`, `origin_outside_europe`, `residents`. KWB-niveauet hedder nu `neighbourhood` i stedet for `Buurt`.
  - Ordbøger: expl/00 (ny celle), expl/01 trin 2 (fuld tabel: hollandsk, dansk, engelsk), nb01 (ny markdown-celle), samlet notebook A1, expl/02 ordliste.
  - `data/processed/` er gendannet med de engelske navne. Kun overskriften i `model_table.csv` er ændret; alle 5.382 rækker er identiske.
  - Notebooks 01-04, den samlede notebook og expl/01-03 er kørt igen fra top til bund uden fejl. expl/04 har fået outputs kopieret fra notebook 04. Notebook 04 og den samlede notebook kørte testdelen igen med **præcis samme kode** (ingen ny brug af testsættet). Alle validerings- og testtabeller er identiske, når navnene oversættes. Forskelle kun i tidsforbrug ved tuning og saga-støj (feature importance ±0,0001, trænings-AP for logistisk regression 0,402/0,403).
  - Docs og beslutningsnotater bruger de nye navne. **Rapporten skal skrive `district_lag1_rate` (ikke `wijk_lag1_rate`), og "bydel/borough" i stedet for stadsdeel.**
- **Ordvalg (10.12, Del A):** "burglaries captured" kunne lyde, som om tyve bliver fanget. Alle labels, kolonnenavne, figurtitler og aksetekster om **indbrud** hedder nu *covered* ("share of burglaries covered", "burglaries covered (10%)"), og funktionen hedder `covered_burglaries`. Hotspots hedder stadig *found*. På dansk: "dækket" om indbrud, "fundet" om hotspots.
  - **`claude/expl-rewrite` indeholder nu også ændringer i `notebooks/AML_group14_final.ipynb`.** Den skal merges, før vi afleverer.
  - Kun tekst er ændret, ingen logik. Den samlede notebook er kørt fra top til bund (279 s, ingen fejl). Alle validerings- og testtabeller er identiske med kørslen før (sammenlignet celle for celle). Forskelle kun i tidsforbrug ved tuning, saga-støj (feature importance ±0,0001, trænings-AP 0,402/0,403) og linjebrydning i én tabel.
  - Figuren til rapporten (gain-kurve med boliger, test) gemmes nu som PNG: `figures/gain_curve_dwellings_test.png` (200 dpi).
  - expl/03 er kørt igen (samme tal). expl/04: trin 1-8 kørt igen, testen **ikke** kørt igen (kun tekst i outputs omdøbt, figuren taget fra den samlede notebook).
- **Uddybning af de forklarede notebooks (10.12, Del B), venter på gennemlæsning:**
  - **Findings (expl/01-04):** alle felter er uddybet til 3-5 sætninger med mærket *"Udkast (AI), skal omskrives med egne ord"*. Observationer = tal og hvad de sammenlignes med. Finding = mønster og en *mulig* forklaring. Betydning = konsekvens for næste trin eller rapporten og et muligt eksamensspørgsmål. **Undtagelse:** expl/02 trin 3 (B03): Habibs egne udkast til Finding og Betydning er ikke rørt, kun Observationer er uddybet.
  - **Resultater (expl/03 og expl/04):** før hver resultattabel og figur en boks "Hvad leder vi efter?" (13 i expl/03, 34 i expl/04), og efter den "Sådan læses tabellen/figuren" kolonne for kolonne med ét regneeksempel.
  - **expl/03, nye afsnit:** "Hvad er et godt output?" (5 krav), CV-foldene som tidslinje med analogien om fem gamle eksamenssæt (Luis, L6), den dobbelte gain-figur forklaret (trappe mod glat kurve, flade kurver, hovedpointen), "Hvorfor ser vej 2 bedre ud?" og "Kan vi skifte nu? Nej" i trin 10a, boligtype og adressetæthed i KWB-ablationen. Kategori 1.1.1 er tjekket i 47022NED's metadata: indbrud og forsøg i selve boligen. 1.1.2 (*box/garage/schuur*) er en separat kategori og ikke med.
  - **Ny fakta-celle i expl/03 (kun validering):** 21 af 73 hotspots (28,8 %) havde 0 indbrud sidste sæson (14 af 37 i 2021, 7 af 36 i 2022). Det forklarer, hvorfor rate-reglens kurve er flad og hopper op ved 1,0.
  - **"Dækket" forklaret** i expl/03, expl/04 og expl/05: dækket er ikke fanget og ikke forhindret. Forhindrede ≈ dækkede x effekt (18,3 % x 26 % ≈ 4,8 %).
  - **expl/02 (B9):** hver lag-feature har nu hvad den måler, et eksempel med `BU0363FD03` i sæson 2015 og hvorfor den kunne hænge sammen med næste sæson (Johnson & Bowers 2004). Ny eksempel-celle: bydel F's rate i 2014 = 9,11.
  - **expl/05** er opdateret med ordvalget, "dækket", vej 1/2, "Hvad er et godt output?", nye begrænsninger og nye eksamensspørgsmål.
  - expl/01-03 er kørt fra top til bund uden fejl (samme tal). expl/04: trin 1-8 kørt igen, testen **ikke** kørt igen. Ingen nye beregninger på testsæsonerne. `data/` er uændret.
- **Habibs rettelser til expl/03 (10.12, eftermiddag):** konkret fravalg af KNN (k = 10 giver kun 11 mulige sandsynligheder, regneeksempel) og neurale net (3.312 rækker, 320 hotspots, Grinsztajn et al. 2022, som ikke er pensum), rå værdi mod percentil (39 % = 0,82, median 3 %) med en generel note om `_pct`-kolonner, CBS' definitioner af *eengezinswoning* (s. 14) og *omgevingsadressendichtheid* (s. 30) fra *Toelichting variabelen KWB 2025*, og et eget afsnit om runde 1 og runde 2 før trin 7. expl/02 trin 6 (Fakta 4): Spearman forklaret med et eksempel med 4 kvarterer. expl/05 opdateret. Bemærk: Toelichting-PDF'en ligger i Overførsler, ikke i kursusmappen.
- **Habibs rettelser 6-8 (10.12):** expl/03 forklarer nu, hvorfor random forest har 500 træer (ikke standard 100, fast fordi flere træer ikke overfitter). Nyt afsnit "Til diskussionen" før "Det har vi nu": 1.1.1 mod 1.1.2 og biler (1.2.1/1.2.2) fra CBS' metadata, en ny fakta-celle med median, 90-percentil, andel nuller og antal indbrud pr. sæson 2013-2022 (kun træning og validering), og at vægtning af nye sæsoner ikke er testet. Findings som "Udkast (AI)". **Final notebook:** kun én ny engelsk markdown-note efter overfitting-tjekket om, at trænings-AP for logistisk regression kan svinge mellem 0,402 og 0,403 (`saga`). Ingen kodeændringer, ikke kørt igen.
- **`expl/05_overblik.ipynb`** er lavet: den røde tråd, beslutningerne, begrænsninger og alle eksamensspørgsmål samlet. Ingen kode og ingen fortolkning af test.
- **Venter på gruppen:** rapporten. Aflevering 11.12.2026 kl. 12:00.

- **Afleveringsfil (10.12, branch `claude/submission`):** `submission/AML_burglary_hotspots_amsterdam.ipynb` er en anonym kopi af den samlede notebook, lavet med `tools/make_submission.py`. Ingen navne, intet gruppenummer, ingen henvisninger til interne filer (CLAUDE.md, docs, expl, notebook 01-04, commits), ingen danske pladsholdere. Kode og outputs er identiske (scriptet tjekker det). Ikke kørt igen. Ændres den samlede notebook, køres scriptet igen.

## 2. Næste skridt

0. **Merge `claude/expl-rewrite` før afleveringen.** Den indeholder nu også ændringer i `notebooks/AML_group14_final.ipynb` (ordvalg og PNG-figuren). Habib læser expl/01-05 igennem og omskriver udkastene.
1. Gruppen tjekker, at tallene i rapporten passer med tillægget i den samlede notebook, og udfylder pladsholderne (sæsonvalget i A3 og Appendix 7).
2. Rapporten skrives (findings og begrundelser med egne ord).
3. Pull requests for iteration 2-6 merges.
4. Før aflevering: tjeklisten i CLAUDE.md afsnit 12 (bl.a. slet `CLAUDE.md`, `CLAUDE.local.md` og `docs/STATUS.md`).

## 3. Besluttet: target, use case og model (B08, 27.11)

- **Use case:** target (rate pr. 1.000 boliger, top 41, B03) beholdes. Kommunens **ressource måles i boliger**, ikke kvarterer, fordi forebyggelsen (låsetjek, breve, rådgivning) koster pr. husstand.
- **Nyttig når:** de udvalgte kvarterer dækker **flere indbrud pr. dækket bolig** end de simple regler (sidste sæsons rate og sidste sæsons antal), når **samme andel af boligerne** dækkes.
- **Hovedmål:** gain-kurve med andel af boliger på x-aksen, rapporteret ved 10 % (plus 5 % og 20 %), og indbrud dækket pr. 1.000 dækkede boliger. **Støttemål:** AP, precision@41, andel af hotspots fundet.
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

- **Fortolkning af testresultaterne** (findings med egne ord).
- **Begrundelser med egne ord** mangler for B01-B12 i `docs/BEGRUNDELSER.md` (og i notaterne).
- **Findings med egne ord** mangler i notebooks og forklarede notebooks (pladsholdere).
- Projektloggen (`docs/PROJEKTLOG.md`) er udkast: iteration 2-6 og oprydningen skal godkendes.
- Pull requests for iteration 2-6 skal merges.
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
