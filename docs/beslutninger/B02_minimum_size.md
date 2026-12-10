# B02: Minimumsstørrelse for kvarterer (antal boliger)
**Iteration / notebook:** Iteration 2, `notebooks/01_explore_data.ipynb`, trin 6

**Hvorfor skal der vælges nu:** Target er indbrud pr. 1.000 boliger. I et kvarter med få boliger giver 1 indbrud en meget høj rate, så små kvarterer kan blive hotspots på ét enkelt indbrud. Vi skal vide, hvilke kvarterer der er med, før target og features bygges i notebook 02.

**Grundlag:** boligtal fra KWB 2023 (B01), kun trænings- og valideringssæsoner 2013-2022. Hotspot-labels nedenfor er **midlertidige** (top 10 % pr. sæson, ties med `>=`), fordi B03 (ties) ikke er besluttet. Kvarterer med 0 boliger er altid udeladt, fordi raten ikke kan beregnes.

**Mulighederne:**

| | A: Kun 0 boliger udelades (minimum 1) | B: Minimum 50 boliger | C: Minimum 100 boliger | D: Minimum 200 boliger |
|---|---|---|---|---|
| **Hvad det betyder i praksis** | 487 kvarterer med. 30 udelades | 424 kvarterer med. 93 udelades | 414 kvarterer med. 103 udelades | 391 kvarterer med. 126 udelades |
| **Indbrud der falder ud (2013-2022)** | 6 (0,0 %) | 134 (0,7 %) | 200 (1,0 %) | 427 (2,1 %) |
| **Fordele** | Ingen kvarterer med boliger mistes. Enklest at forklare | Fjerner de 63 mindste kvarterer med boliger (1-49 boliger), som har høj hotspot-andel på meget få indbrud | Fjerner også kvarterer, hvor 1 indbrud er nok til at blive hotspot (under ca. 96 boliger) | Mest stabile rater. Fjerner næsten al støj fra små kvarterer |
| **Ulemper og risici** | Kvarterer med 1-49 boliger får 19 % af alle hotspot-labels, men har 0,6 % af indbruddene. Meget støj i target | Kvarterer med 50-99 boliger er stadig med (1 indbrud er nok til hotspot) | Lidt flere indbrud mistes end B (66 flere). Grænsen 100 er et rundt tal, som skal begrundes | Mister 2,1 % af indbruddene og 126 kvarterer. Kommunen får ingen forudsigelse for flere kvarterer |
| **Konsekvens for resten af projektet** | Target styres delvist af tilfældige enkeltindbrud i små kvarterer. Kan give dårlig gain-kurve målt på indbrud | Færre støjende hotspots. De udelukkede kvarterer skal nævnes i rapporten | Som B. Grænsen kan begrundes med "1 indbrud er nok" | Som C, men flere kvarterer uden forudsigelse |
| **Kobling til kurset** | L2: datakvalitet (accuracy, validity). L7: sparse data giver fejl ved høje værdier | L2: man må droppe rækker, men det kræver et argument. L7: sparse data | Som B | Som B. L2: representativeness, hvis mange kvarterer fjernes |

**Fakta fra data, der er relevante:** (fra notebook 01, trin 6. Kun sæson 2013-2022)

*Hvor mange kvarterer og indbrud rammes af hver grænse:*

| Minimum (boliger) | Kvarterer udeladt | Indbrud udeladt | Andel af alle indbrud |
|---|---|---|---|
| 1 (kun 0 boliger) | 30 | 6 | 0,0 % |
| 25 | 86 | 110 | 0,6 % |
| 50 | 93 | 134 | 0,7 % |
| 100 | 103 | 200 | 1,0 % |
| 200 | 126 | 427 | 2,1 % |
| 500 | 181 | 1.310 | 6,6 % |

*Hotspots pr. størrelsesgruppe (midlertidig label, kun 0 boliger udeladt):*

| Boliger | Kvarterer | Andel af kvarter-sæsoner der er hotspot | Andel af alle hotspot-labels | Andel af alle indbrud |
|---|---|---|---|---|
| 1-49 | 63 | 14,9 % | 19,1 % | 0,6 % |
| 50-99 | 10 | 27,0 % | 5,5 % | 0,3 % |
| 100-199 | 23 | 27,4 % | 12,8 % | 1,1 % |
| 200-499 | 55 | 17,5 % | 19,6 % | 4,4 % |
| 500+ | 336 | 6,3 % | 43,0 % | 93,5 % |

*Hvor meget skal der til for at blive hotspot:*
- 90-percentilen af raten (indbrud pr. 1.000 boliger) faldt fra 18,4 i sæson 2013 til 4,8 i sæson 2022. Medianen over de 10 sæsoner er ca. 10,3.
- Ved den grænse er **1 indbrud nok** til at blive hotspot i et kvarter med under ca. 96 boliger. Et kvarter med 1.000 boliger skal have ca. 10 indbrud.
- I de senere sæsoner (grænse ca. 5) er 1 indbrud nok helt op til ca. 200 boliger.

*Stabilitet: hvor mange hotspots i sæson t er også hotspot i sæson t+1:*

| Boliger | Hotspots i sæson t | Også hotspot i t+1 |
|---|---|---|
| 1-49 | 85 | 25,9 % |
| 50-99 | 23 | 43,5 % |
| 100-199 | 60 | 41,7 % |
| 200-499 | 82 | 35,4 % |
| 500+ | 191 | 28,3 % |

*Andet:*
- De 30 kvarterer med 0 boliger har kun 6 registrerede boligindbrud i alt i 2013-2022.
- Grænsen sættes ud fra KWB 2023 og gælder derfor de samme kvarterer i alle sæsoner.
- Hotspot-andelen (top 10 %) beregnes blandt de kvarterer, der er tilbage. En højere grænse ændrer altså også, hvilke store kvarterer der kommer i top 10 %.

**Hvad Coen kunne spørge om til eksamen:**
1. "Hvorfor netop denne grænse og ikke en anden? Hvad sker der med resultaterne, hvis I flytter den?"
2. "Hvad gør kommunen med de kvarterer, I har smidt ud?"
3. "Valgte I grænsen ud fra testdata?" (Svar: nej, kun sæson 2013-2022.)

**Teknisk vurdering:** A lader små kvarterer fylde meget i target: kvarterer med 1-49 boliger får 19 % af hotspot-labels, men står kun for 0,6 % af indbruddene. Det passer dårligt til en use case, hvor kommunen vil dække flest mulige indbrud. Forskellen mellem B og C er lille (10 kvarterer og 66 indbrud), og C kan begrundes direkte med, at 1 indbrud er nok til at blive hotspot under ca. 96 boliger. D koster mærkbart flere indbrud. Teknisk er B eller C det mest oplagte. Et alternativ uden grænse er at ændre selve target (fx et minimum antal indbrud ud over raten). Det hænger sammen med B03 og er ikke undersøgt her. **Valget er gruppens.**

**Gruppens beslutning:** Mulighed C. Minimum 100 boliger (KWB 2023). Kvarterer med færre boliger udelades i alle sæsoner.

**Begrundelse med egne ord:** _(udfyldes af gruppen)_
