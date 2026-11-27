# Projektlog: AML gruppe 14

> Denne fil i repoet indeholder iterationer fra og med iteration 2. Iteration 0 og 1 står i gruppens egen projektlog (SharePoint / kursusmappen).
> Udkastene er skrevet af Claude Code ud fra koden og output. **Gruppen retter og godkender.**

Fast format: **Hvad gjorde vi → Hvorfor → Hvad fik vi ud af det → Problemer vi løste → Kobling til kurset → Næste skridt.**

---

## Iteration 2: Udforsk data (`notebooks/01_explore_data.ipynb`) _(udkast, ikke godkendt)_

Forklaret version: `expl/01_iteration_explained.ipynb`. Beslutninger: B01 og B02 (`docs/beslutninger/`).

### Hvad gjorde vi?
1. Talte indbrud pr. kalendermåned for hele Holland (2012-2025).
2. Lavede et udsnit for Amsterdam (517 kvarterer x 177 måneder = 91.509 rækker) og gemte det i `data/processed/`.
3. Talte indbrud pr. år i Amsterdam og beregnede ændringen 2012-2019, 2019-2025 og 2012-2025.
4. Lagde månederne sammen til mørkesæsoner (okt-mar, navngivet efter startåret) og beskrev, hvor mange indbrud et kvarter har pr. sæson (median, andel med 0, 90-percentil).
5. Hentede KWB 2024 (`85984NED`) og KWB 2025 (`86165NED`) via CBS' API og gemte en kopi i `data/raw/`. Fandt boligkolonnen (`Woningvoorraad_35`) via CBS' egne kolonnebeskrivelser.
6. Tjekkede, om politiets 517 kvarterkoder findes i KWB, og beskrev fordelingen af antal boliger.
7. Tjekkede kvarterkoderne i KWB 2013-2023 (fakta til B01).
8. **B01:** gruppen valgte boligtal fra KWB 2023 (`85618NED`) som fast nævner for alle sæsoner. KWB 2023 blev hentet og gemt.
9. Lavede en robusthedstest: hotspot-labels med KWB 2023 og med KWB 2025 som nævner (kun træningssæsoner 2013-2020).
10. Beregnede fakta til minimumsstørrelse (kun sæson 2013-2022). **B02:** gruppen valgte minimum 100 boliger.
11. Fjernede den ødelagte `kwb2024.xlsx` og oprettede `.venv` igen.

### Hvorfor?
- Månedsfordelingen skulle vise, om mørkesæsonen er det rigtige tidspunkt for forebyggelse.
- Faldet over tid er drift og påvirker, hvordan target og features skal defineres.
- Sparsiteten pr. sæson viser, hvor meget tilfældigheder fylder, og at små kvarterer er et problem for en rate.
- Target er indbrud pr. 1.000 boliger, så vi skal have antal boliger pr. kvarter, og koderne skal kunne kobles.
- KWB-år og minimumsstørrelse skulle ligge fast, før target bygges i notebook 02.

### Hvad fik vi ud af det? (fakta)
| | |
|---|---|
| Sæson okt-mar | Ca. 58 % af alle indbrud. Højest i december-januar, lavest i juni |
| Fald i Amsterdam | -74,1 % (2012-2025), -42,9 % (2012-2019), -54,7 % (2019-2025) |
| Sparsitet | Median 5 indbrud pr. kvarter i sæson 2012, 1 fra sæson 2020. 24 % med 0 i 2012, ca. 38-39 % i 2020-2022 |
| Kodematch | KWB 2023, 2024 og 2025: 517 af 517. KWB 2013-2022: 0 af 517 (gamle koder, 97 eller 479 kvarterer) |
| Boligtal (KWB 2024) | Median 864. 30 kvarterer med 0 boliger, 102 under 100 |
| Ændring på ét år | 237 af 517 kvarterer ændrede antal boliger fra 1.1.2024 til 1.1.2025. Største: +773 |
| Robusthedstest | 22 af 3.888 labels (0,6 %) skifter mellem KWB 2023 og KWB 2025 |
| Små kvarterer | Kvarterer med 1-99 boliger fik ca. 25 % af hotspot-labels, men har under 1 % af indbruddene. 1 indbrud er nok til hotspot under ca. 96 boliger |
| Efter B02 | 414 kvarterer med. 103 udeladt, svarende til 1,0 % af indbruddene i 2013-2022 |

### Problemer vi løste
| Problem | Årsag | Løsning |
|---|---|---|
| `kwb2024.xlsx` kunne ikke læses | Filen var gemt som tekst med millioner af erstatningstegn | Hentet KWB via API i stedet. Filen fjernet med `git rm` |
| `.venv` kunne ikke oprettes | Der lå en tom **fil** ved navn `.venv`, som var committed ved en fejl | Filen fjernet med `git rm`, miljøet oprettet igen |
| Koder matchede ikke | CBS fylder tekst ud med mellemrum (`"Buurt     "`) | `.str.strip()` |
| KWB 2013 gav en fejl | Kodekolonnen hedder `RegioS` i 2013, ikke `WijkenEnBuurten` | Særskilt kolonnenavn for 2013 |
| Ældre KWB-år kan ikke kobles | Amsterdam fik nye kvarterkoder fra KWB 2023 | B01: fast boligtal fra KWB 2023 |

### Kobling til kurset
- **L2, datakvalitet:** timeliness (hvornår kendes KWB?), consistency (nye kvarterkoder), completeness (0 manglende boligtal), validity (antal boliger som nævner).
- **L2, kobling af datakilder:** Coens app-eksempel. Vi viser, at 517 af 517 kvarterer kan kobles fra KWB 2023.
- **L2, drift:** faldet på 74 % og corona-sæsonerne.
- **L2 og L10, leakage:** KWB *t* var ikke kendt 1. oktober i tidligere sæsoner. Derfor venter KWB-features til ablationen i iteration 4.
- **L7, sparse data:** få indbrud giver store tilfældige udsving, især i små kvarterer.
- **Kapoor & Narayanan (2023):** temporal leakage.

### Næste skridt
- Iteration 3 (`notebooks/02_build_dataset.ipynb`): sæsontabel, target efter B03 og features (B04).
- Gruppen udfylder begrundelserne i B01 og B02 og findings-felterne i notebook 01.
- I rapporten: nævn målefejlen i nybyggeri, de 4 kvarterer med andre grænser i KWB 2023, og at kommunen i drift ville bruge det nyeste KWB eller BAG.
