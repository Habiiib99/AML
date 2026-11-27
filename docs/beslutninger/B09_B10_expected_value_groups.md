# B09 + B10: Expected value og grupper til error analysis
**Iteration / notebook:** Iteration 5, `notebooks/04_evaluation_fairness.ipynb`, trin 3-4

**Hvorfor skal der vælges nu:** Iteration 5 starter med den dybere evaluering af den endelige model (logistisk regression R1, B08). Coen (L9) accepterer en expected value med begrundede antagede priser, og error analysis (L7) kræver, at vi på forhånd vælger, hvilke grupper vi deler resultaterne op i. Begge dele skal ligge fast, før vi beregner noget pr. gruppe, og før den ene testkørsel.

**Grundlag:** Den endelige model er trænet igen på 2013-2020 med parametrene fra B08 og giver samme validerings-AP som i notebook 03 (0,273). Alle fakta er fra træning (2013-2020) og validering (2021-2022). Ingen testsæsoner.

---

## Del 1 (B09): Laver vi expected value, og med hvilke priser?

### Fakta fra data (validering 2021-2022, gennemsnit pr. sæson)
De 414 kvarterer har 473.497 boliger og 879,5 indbrud pr. sæson.

| Andel af boliger dækket | Boliger | Indbrud i de dækkede boliger: endelig model | Rate-regel | Antal-regel |
|---|---|---|---|---|
| 5 % | 23.675 | 91,6 | 70,4 | 52,4 |
| 10 % | 47.350 | **161,5** | 138,4 | 110,7 |
| 20 % | 94.699 | 260,8 | 241,3 | 224,2 |

**Hvad antagelserne betyder (eksempel, ikke en beslutning):** med en effekt på 26 % og en pris pr. indbrud på 1.500 euro eller 6.600 euro (se kilderne nedenfor):

| Andel af boliger | Højeste pris pr. husstand, før det ikke betaler sig (1.500 euro pr. indbrud) | (6.600 euro pr. indbrud) |
|---|---|---|
| 5 % | 1,51 euro (model), 1,16 (rate), 0,86 (antal) | 6,64 (model), 5,10 (rate), 3,80 (antal) |
| 10 % | 1,33 (model), 1,14 (rate), 0,91 (antal) | 5,85 (model), 5,02 (rate), 4,01 (antal) |
| 20 % | 1,07 (model), 0,99 (rate), 0,92 (antal) | 4,73 (model), 4,37 (rate), 4,06 (antal) |

- Med disse antagelser betaler forebyggelsen sig kun, hvis den koster **få euro pr. husstand** (fx et brev eller en folder). Låse og hængsler til 200-500 euro pr. husstand betaler sig ikke alene på den materielle skade.
- **Forskellen mellem model og regler** afhænger ikke af prisen pr. husstand, fordi der dækkes lige mange boliger. Ved 10 % af boligerne fanger modellen 23,1 flere indbrud end rate-reglen og 50,8 flere end antal-reglen pr. sæson. Med 26 % effekt er det 6,0 og 13,2 flere forebyggede indbrud, svarende til ca. 9.000-40.000 euro (rate-reglen) og 20.000-87.000 euro (antal-reglen) pr. sæson.

### Mulige kilder til priserne (fundet 27.11.2026)
| Antagelse | Tal | Kilde | Bemærkning |
|---|---|---|---|
| Pris pr. indbrud (tyveri fra bolig) | Median 1.500 euro pr. tilfælde (25-75 %: 500-5.000). I alt 256 mio. euro for 48.000 tilfælde i 2023, dvs. ca. 5.300 euro i gennemsnit | CBS, *Schade van criminaliteit tegen burgers* (2024), tabel 3.1.1 og 3.2.1, Veiligheidsmonitor 2023: [kap. 3](https://www.cbs.nl/nl-nl/longread/rapportages/2024/schade-van-criminaliteit-tegen-burgers/3-financiele-schade), [metode](https://www.cbs.nl/nl-nl/longread/rapportages/2024/schade-van-criminaliteit-tegen-burgers/2-data-en-methode) | Kun materiel skade for ofret. Gennemsnittet er vores egen division af CBS' totaler |
| Skade på huset ved (forsøg på) indbrud | Median 500 euro (100-1.300). 121 mio. euro for 94.000 tilfælde, ca. 1.300 euro i gennemsnit | Samme CBS-rapport | Inkluderer forsøg. Ikke de samme tilfælde som tyveri-linjen, så summen (ca. 6.600 euro) er groft |
| Vergoedt af forsikring | 112 mio. euro for tyveri ved woninginbraak (2023) | [CBS, kap. 4](https://www.cbs.nl/nl-nl/longread/rapportages/2024/schade-van-criminaliteit-tegen-burgers/4-vergoeding-financiele-schade-criminaliteit) | Viser, at en stor del af skaden ikke dækkes af forsikring |
| Ikke-materiel skade | Ruim halvdelen af ofrene føler sig mindre sikre. 17 % fik økonomiske problemer | [CBS nyhed 2023](https://www.cbs.nl/nl-nl/nieuws/2023/36/ruim-helft-slachtoffers-woninginbraak-voelt-zich-minder-veilig) | Ikke sat i euro. Uden den bliver prisen pr. indbrud for lav |
| Samfundets omkostninger pr. forbrydelse | "Enkelte hundrede til enkelte tusinde euro" pr. delikt | WODC, *Criminaliteit en Rechtshandhaving* (2005), omtalt i [Repub](https://repub.eur.nl/pub/106952/Repub_106952.pdf) | Gammelt tal. Inkluderer fx politi og retsvæsen |
| Effekt af forebyggelse | 26 % lavere risiko for (fuldførte) indbrud i nybyggeri med indbygget sikring (Bouwbesluit 1999) | Vollaard & Van Ours (2011), *Economic Journal* 121(552), omtalt i [DSP-groep 2018](https://www.dsp-groep.nl/wp-content/uploads/18ONPKVW-PKVW-onder-de-loep-DSP-2018-1.pdf) og [IADB](https://plataformadeevidencias.iadb.org/en/casos-avaliados/regulation-built-home-security-netherlands) | **26 % er ikke tjekket i selve artiklen.** Gælder låse og hængsler, ikke breve. Ingen effekt på forsøg |
| Pris for indbygget sikring | Ca. 400 euro pr. bolig | Interview med Ben Vollaard ([stedebouwarchitectuur.nl](https://www.stedebouwarchitectuur.nl/sites/default/files/oldarticlefiles/InterviewBenVollaard.pdf)) | Nybyggeri, ikke eftermontering |
| Kommunal tilskud til låse og hængsler | Fx Amstelveen max 300 euro (500 euro for fuldt PKVW), Roosendaal 50 % op til 250 euro, Waddinxveen 25 % op til 200 euro | Oversigt hos [Slimster](https://slimster.nl/inbraakbeveiliging/subsidie-beveiliging-woning/) | Kommerciel side, måske forældet. Viser niveauet 200-500 euro |
| Brev, folder, rådgivning | **Ingen kilde fundet** | | Skal antages. Fx tryk og porto |

### Mulighederne
| | A: Ingen expected value | B: Kun forskellen mellem model og regler | C: Break-even-analyse med scenarier |
|---|---|---|---|
| **Hvad det betyder i praksis** | Gain-kurven med boliger (B08) står alene | Ekstra forebyggede indbrud og sparet skade, når modellen og en regel dækker lige mange boliger. Kræver kun effekt og pris pr. indbrud | Som B + den højeste pris pr. husstand, hvor forebyggelsen betaler sig, for 2-3 scenarier (fx brev, rådgivning, låse) |
| **Fordele** | Ingen usikre antagelser | Pris pr. husstand går ud, fordi den er ens. Færre antagelser | Svarer direkte på "kan det betale sig?". Coen accepterer begrundede antagelser (L9). Viser, hvilke tiltag der passer til modellen |
| **Ulemper og risici** | "Leave no stone unturned": Coen nævnte expected value som mulighed | Siger ikke, om forebyggelsen betaler sig i det hele taget | Mest arbejde. Resultatet afhænger meget af effekten, som er usikker. Kan se negativ ud for dyre tiltag |
| **Konsekvens for resten af projektet** | Intet ekstra | Én tabel i Results | Én tabel + en kort diskussion af antagelserne |
| **Kobling til kurset** | L7 | L9 (expected value, "feel free to make some assumptions") | L9, L7 (forretningsværdi) |

**Hvis I vælger B eller C, skal I også vælge:**
1. Pris pr. indbrud: median (1.500 euro) eller gennemsnit (ca. 5.300-6.600 euro)? Med eller uden skade på huset?
2. Effekt: 26 % (låse, nybyggeri) eller en lavere antagelse for breve og rådgivning?
3. Ved C: hvilke scenarier for pris pr. husstand?

---

## Del 2 (B10): Hvilke grupper bruges til error analysis?

### Fakta fra data (kun træning og validering)
**Stadsdeel** (første bogstav i wijk-koden. Navne ud fra KWB's wijk-navne):

| Stadsdeel | Kvarterer | Hotspots træning (8 sæsoner) | Hotspots validering (2 sæsoner) | Indbrud validering |
|---|---|---|---|---|
| A (Centrum) | 67 | 28 | 17 | 258 |
| E (West) | 61 | 15 | 11 | 359 |
| F (Nieuw-West) | 60 | 90 | 10 | 265 |
| K (Zuid) | 63 | 12 | 11 | 269 |
| M (Oost) | 56 | 26 | 3 | 204 |
| N (Noord) | 51 | 77 | 13 | 198 |
| S (Weesp) | 19 | 20 | 3 | 50 |
| T (Zuidoost) | 37 | 52 | 5 | 156 |

**Kvarterstørrelse** (boliger, KWB 2023):

| Boliger | Kvarterer | Hotspots træning | Hotspots validering | Indbrud validering |
|---|---|---|---|---|
| 100-249 | 33 | 63 | 8 | 32 |
| 250-499 | 45 | 60 | 22 | 109 |
| 500-999 | 110 | 91 | 27 | 331 |
| 1000-1499 | 109 | 63 | 9 | 482 |
| 1500+ | 117 | 43 | 7 | 805 |

**Gentagne og nye hotspots** (var kvarteret også hotspot sidste sæson?):

| | Træning | Validering |
|---|---|---|
| Gentagne (også hotspot sidste sæson) | 122 (38 %) | 17 (23 %) |
| Nye (ikke hotspot sidste sæson) | 198 (62 %) | 56 (77 %) |

- Validering har kun **73 hotspots** i alt. Pr. stadsdeel er det 3-17, pr. størrelsesgruppe 7-27. Fx kan 1 ekstra fanget hotspot i stadsdeel M ændre andelen med 33 procentpoint (1 af 3).
- Med 3 størrelsesgrupper (100-499, 500-999, 1000+) bliver det 30, 27 og 16 hotspots i validering.
- Stadsdelene har meget forskellige hotspot-andele i træning (fx F 90 og K 12), men i validering ser det anderledes ud (F 10, K 11).
- Stadsdeel og indkomst/herkomst hænger formentlig sammen. Det er relevant for fairness (B11), så de to analyser bør ikke blandes sammen.

### Mulighederne
| | A: Alle tre (stadsdeel, størrelse, gentagne/nye) | B: Størrelse (3 grupper) + gentagne/nye | C: A + resultater pr. sæson |
|---|---|---|---|
| **Hvad det betyder i praksis** | Hovedmål og støttemål vist pr. gruppe i de tre opdelinger | Kun de to opdelinger med flest hotspots pr. gruppe | Som A, plus hver valideringssæson (og senere testsæson) for sig |
| **Fordele** | Dækker de tre ideer i CLAUDE.md. Stadsdeel er let at forklare for kommunen | Mindre støj. Gentagne/nye svarer på "finder modellen mere end sidste sæsons liste?" | Viser drift (L2), som CLAUDE.md beder om |
| **Ulemper og risici** | Stadsdel med 3-5 hotspots giver meget usikre tal. Overlapper med fairness | Ingen geografisk opdeling | Endnu flere små tal |
| **Konsekvens for resten af projektet** | 3 tabeller i error analysis | 2 tabeller | 3-4 tabeller. Pr. sæson skal alligevel vises for test (CLAUDE.md iteration 5 punkt 6) |
| **Kobling til kurset** | L7 (disaggregation, spam-eksemplet) | L7, L10 (KISS) | L7, L2 (drift) |

**Også at vælge:** vises error analysis på validering, på test (som del af den ene testkørsel), eller begge? Test har 3 sæsoner og dermed flere hotspots pr. gruppe.

---

## Hvad Coen kunne spørge om til eksamen
1. "Hvilke priser brugte I i expected value, og hvad sker der med konklusionen, hvis effekten kun er halvt så stor?"
2. "Kan det overhovedet betale sig for kommunen at forebygge, og med hvilket tiltag?"
3. "Hvor laver modellen flest fejl, og kan I sige noget om grupper med kun 3 hotspots?"

## Teknisk vurdering
- **B09:** C giver det mest brugbare svar til kommunen og passer til Coens råd om begrundede antagelser. B er et godt minimum, fordi den kun kræver to antagelser. Effekten på 26 % er den svageste antagelse: den gælder låse i nybyggeri, er ikke tjekket i selve artiklen, og breve har sandsynligvis en mindre effekt. Uanset valget bør resultatet vises for flere værdier (en lille følsomhedsanalyse), ikke kun ét tal.
- **B10:** B er den mest robuste med kun 73 hotspots i validering. Stadsdeel kan stadig vises som beskrivelse, men tallene bliver meget usikre. Resultater pr. sæson (C) skal alligevel vises for test.
- **Valget er gruppens.**

**Gruppens beslutning:** (27.11.2026)
- **B09: mulighed B.** Forskellen mellem model og regler ved samme andel af boliger, vist som tabel.
  - Følsomhed: pris pr. indbrud **1.500 euro** (CBS-median) og **ca. 5.300 euro** (CBS-gennemsnit for tyveri, 256 mio. / 48.000). **6.600 euro bruges ikke.**
  - Effekt: **26 %** (Vollaard & Van Ours 2011, verificeret af gruppen i abstractet: risikoen faldt fra 1,1 % til 0,8 % om året i nybyggeri) og **10 %** som antagelse for breve og rådgivning.
  - Break-even fra mulighed C bruges kun som **én sætning i diskussionen**, ikke som tabel.
  - Mulig motivation til introduktionen (citat fra abstractet hos Vollaard & Van Ours 2011): "does not target preventative measures at homes that are most at risk".
- **B10: mulighed B.** Kvarterstørrelse i 3 grupper (**100-499, 500-999, 1000+** boliger) og **gentagne vs. nye hotspots**.
  - Vises på validering nu og på test i den ene testkørsel.
  - Stadsdeel bruges **ikke** i error analysis, men gemmes til fairness (B11).
  - Resultater pr. sæson vises for test.

**Begrundelse med egne ord:** _(udfyldes af gruppen)_
