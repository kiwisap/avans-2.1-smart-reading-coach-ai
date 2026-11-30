# AI verantwoording: Smart Reading Coach

Dit document hoort bij het LU2 AI prototype en volgt de eerste fase van de data science levenscyclus: begrijpen wat het
probleem is, voor wie, met welke data, en of AI daar verantwoord bij kan helpen. Ik beschrijf de context, de
stakeholders, de data, waarom ik voor AI kies, de risicoanalyse volgens de EU AI Act, privacy en het ethisch kader. Waar de
afweging afhangt van keuzes van de opdrachtgever, staat dat erbij.

## 1. Context en probleem

Nederlandse jongeren lezen steeds slechter. In PISA 2025 haalde 39% van de 15-jarigen het leesniveau niet dat nodig is om
goed mee te doen in de samenleving; in 2022 was dat 33% en in 2018 ongeveer een kwart. Zij lopen het risico laaggeletterd
het onderwijs te verlaten. Leesvaardigheid groeit vooral door veel en gevarieerd te lezen, en dat begint bij leesplezier:
een tekst die aansluit bij wat je interessant vindt en die niet te moeilijk is.

Het Lectoraat Digitale Didactiek wil daarom MBO en NT2 studenten van Curio stimuleren **meer en gevarieerder** te lezen.
Studenten weten vaak niet wat bij hen past. Te moeilijk materiaal wordt afgewezen of niet afgemaakt, materiaal zonder
link met hun interesses wordt niet gekozen. Dat zie ik ook in de dataset: maar 30% van de interacties is positief
(gelezen, geliket of opgeslagen; welke types positief zijn leid ik af uit de cijfers die studenten erbij gaven), en
*niet afgemaakt* en *afgewezen* komen samen vaker voor dan alle positieve interacties bij elkaar.

Voor NT2 studenten komt daar nog iets bij: hun Nederlands is nog in ontwikkeling, terwijl ze inhoudelijk vaak meer
aankunnen. Een tekst moet dan passen bij hun taalniveau zonder kinderachtig te zijn.

**Maatschappelijke relevantie.** Lezen is een basisvaardigheid: wie niet goed leest, heeft moeite met een bijsluiter, een
brief van de gemeente of een werkinstructie. MBO studenten gaan vaak direct na hun opleiding aan het werk. Een hulpmiddel
dat lezen leuker en makkelijker maakt, raakt dus aan kansengelijkheid, niet alleen aan een cijfer voor Nederlands.

## 2. Stakeholders

| Stakeholder | Belang | Wat betekent dat voor het ontwerp |
| --- | --- | --- |
| Student (MBO, NT2, 16 jaar en ouder) | Iets vinden dat leuk is en niet te moeilijk | Snel advies, uitleg in eenvoudige taal, nooit verplichtend |
| Docent | Zicht op wat een student leest, om het gesprek erover te voeren | Docentweergave met leeslijst, advies en uitleg; geen beoordeling |
| Lectoraat Digitale Didactiek (opdrachtgever) | Weten of AI studenten meer en gevarieerder laat lezen | Meten of het advies gebruikt wordt (bron advies of catalogus) |
| Curio (school) | Verantwoord gebruik van data van studenten | Dataminimalisatie, geen gevoelige kenmerken, AVG en AI Act |
| Ouders of verzorgers (bij minderjarigen) | Veilig gebruik van gegevens van hun kind | Geen profilering met rechtsgevolgen, transparantie |

## 3. Doel en succescriteria

**Doel van het prototype:** op basis van interesses, leesniveau, voorkeuren en leesgeschiedenis 3 tot 5 passende
leesmaterialen aanraden en per materiaal uitleggen waarom het past.

| Criterium | Meting | Resultaat prototype |
| --- | --- | --- |
| Beter dan zonder AI | hitrate@5 en AUC tegen de regels en populariteit (notebook 06) | hitrate@5 0.33 tegen 0.17 (regels) en 0.24 (populariteit); AUC 0.83 tegen 0.64 |
| Persoonlijk | AUC per student boven 0.75 | 0.79 |
| Eerlijk | AUC per leesniveau, leeftijd en taalniveau verschilt hooguit 0.05 van het gemiddelde | 0.80 tot 0.86 bij een gemiddelde van 0.83 |
| Gevarieerd | Vijf titels lijken weinig op elkaar; een groot deel van de catalogus wordt aangeraden | Gelijkenis binnen het advies een derde lager door de variatiestap; 40% van de catalogus komt in een advies (notebook 08) |
| Uitlegbaar | Elk advies heeft een uitleg die klopt met de reden | Verhaaltje van Bo, opgebouwd uit de kenmerken van het model |
| Gebruikt in de praktijk | Aandeel tips van Bo dat op de leeslijst komt en gelezen wordt | Wordt gemeten in de app (`advice_suggestions`), nog geen echte data |

## 4. Data

**Bron.** De opdrachtgever leverde een xlsx met drie sheets: 283 leesmaterialen (boeken, online artikelen, blogs,
dichtbundels, kranten en tijdschriften), 100 studenten en 2000 interacties tussen januari en oktober 2026.

**Kwaliteit.** De kolom `gegevensstatus` laat zien dat de interacties en een deel van de catalogus **gesimuleerd** zijn.
In notebook 01 vond ik onder andere: inconsistente schrijfwijzen, getallen als tekst, onmogelijke waarden (negatieve
pagina's), dubbele materialen, thema's in de verkeerde kolom en een `materiaal_id` dat niet uniek is. Alle keuzes bij het
opschonen staan in notebook 01 en in `src/reading_coach/data_cleaning.py`.

**Nieuwe data uit de app.** In de app ontstaat echte data: het leesprofiel, de leeslijst (met de bron: advies, catalogus
of docent), de sterren na het lezen en welke tips Bo liet zien. Daarmee kan het model later op echt gedrag trainen. Dat
vraagt eerst een afspraak met Curio over doel, bewaartermijn en informatie aan studenten (zie privacy).

**Wat ik bewust niet gebruik.** Leeftijd, thuistaal of afkomst gaan niet het model in. Ze zijn niet nodig om een passende
tekst te vinden en zouden het risico op ongelijke behandeling vergroten. Leeftijd gebruik ik alleen om te controleren of
het model voor elke groep even goed werkt.

## 5. Is AI de juiste tool?

| Vraag | Antwoord |
| --- | --- |
| Kan het zonder AI? | Ja, de eerste versie van de app gebruikte vaste regels (niveau, thema's, type). Dat is uitlegbaar en werkt zonder data. |
| Wat voegt AI toe? | Het model leert **hoe zwaar** elk signaal weegt en combineert ze, inclusief de smaak van vergelijkbare studenten en wat een student eerder goed vond. Op de test interacties haalt het een AUC van 0.83 tegen 0.64 voor de regels, en een hitrate@5 van 0.33 tegen 0.17. |
| Wat kost AI? | Meer complexiteit, een extra service, data nodig om te leren, minder voorspelbaar. |
| Conclusie | AI is zinvol **naast** de regels: het model geeft het advies, de regels blijven als terugval als de service niet bereikbaar is. Omdat de data gesimuleerd is, moet de meerwaarde met echte studenten bevestigd worden. |

Ik heb bewust gekozen voor een **uitlegbaar** model (random forest op begrijpelijke kenmerken) en niet voor een generatief
taalmodel. Een taalmodel kan boeken verzinnen die niet in de catalogus staan, en de uitleg moet kloppen met de echte reden.

## 6. EU AI Act: classificatie en risicoanalyse

### 6.1 Rollen

Het projectteam ontwikkelt het systeem en is daarmee **aanbieder** (provider). Curio zou het systeem gebruiken onder eigen
verantwoordelijkheid en is dan **gebruiksverantwoordelijke** (deployer). Beide rollen hebben eigen verplichtingen.

### 6.2 Classificatie

**Verboden praktijken (artikel 5):** nee. Het systeem manipuleert niet, maakt geen misbruik van de kwetsbaarheid van
jongeren, doet niet aan social scoring en herkent geen emoties.

**Hoog risico (artikel 6 en bijlage III, punt 3 onderwijs):** bijlage III noemt AI die toegang tot onderwijs bepaalt,
leerresultaten beoordeelt, het passende onderwijsniveau van een persoon bepaalt of verboden gedrag tijdens toetsen
bewaakt. Dit systeem doet een **vrijblijvende leessuggestie** voor vrij lezen. Het beslist niet over toelating, cijfers of
niveau, en de student mag het advies negeren. Het leesniveau is invoer die de student zelf opgeeft, geen uitkomst van het
systeem. **Conclusie: geen hoog risico; het valt onder minimaal risico.**

**Wanneer verandert dat?** Als het advies of het leesgedrag gebruikt gaat worden om een student te **beoordelen**, een
**niveau toe te kennen** of mee te tellen in een **cijfer**, dan wordt het systeem hoog risico (bijlage III, punt 3b en
3c). Die grens leg ik vast: de docentweergave is voor begeleiding, niet voor beoordeling. Het model voorspelt daarom ook
geen leesniveau.

**Wat geldt wel:**

* **AI geletterdheid (artikel 4):** geldt sinds februari 2025, voor aanbieder en gebruiksverantwoordelijke. Docenten die
  de docentweergave gebruiken krijgen uitleg over wat het model wel en niet kan (zie `docs/uitlegbaarheid.md`).
* **Transparantie:** de app laat zien dat het advies van AI komt, waarom een titel past, en wanneer de vaste regels het
  overnemen. Een formele transparantieplicht uit artikel 50 geldt hier niet (geen chatbot, geen gegenereerde beelden of
  teksten die echt lijken), maar voor jongeren vind ik het de juiste keuze.
* **Tijdlijn:** de Digital Omnibus on AI (aangenomen in juli 2026) heeft de regels voor hoog risico systemen uit bijlage
  III verschoven van 2 augustus 2026 naar 2 december 2027. Dat verandert de classificatie niet, alleen het moment waarop de
  zwaardere eisen zouden gelden als het systeem ooit hoog risico wordt.

### 6.3 Risicoanalyse

Kans en impact op een schaal van 1 (laag) tot 3 (hoog). Het risico is kans maal impact, voor en na de maatregelen.

| Risico | Kans | Impact | Risico | Maatregel in het prototype | Rest |
| --- | --- | --- | --- | --- | --- |
| Het advies wordt gebruikt om een student te beoordelen (verschuiving naar hoog risico) | 2 | 3 | 6 | Docentweergave alleen voor begeleiding; geen scores of rangorde van studenten; vastgelegd in dit document | 3 |
| Een groep studenten krijgt structureel slechter advies (bias) | 2 | 2 | 4 | Geen gevoelige kenmerken in het model; AUC per groep gemeten (notebook 06) | 2 |
| Filterbubbel: steeds hetzelfde soort tekst | 3 | 2 | 6 | Variatiestap (notebook 08), licht uitdagend niveau toegestaan, catalogus blijft vrij te doorzoeken | 2 |
| Te moeilijk advies ontmoedigt de student | 2 | 2 | 4 | Nooit meer dan een niveau boven het eigen niveau; model leert dat te moeilijk materiaal wordt afgewezen | 2 |
| Uitleg klopt niet met de echte reden (misleiding) | 2 | 2 | 4 | Uitleg wordt opgebouwd uit de kenmerken die het model gebruikte, geen generatief taalmodel | 1 |
| Datalek van leesgedrag van (minderjarige) studenten | 1 | 3 | 3 | AI service krijgt geen naam, e-mail of id; API sleutel; data niet in git; geheimen alleen in Render | 2 |
| Model werkt op echte data slechter dan op de gesimuleerde data | 3 | 2 | 6 | Regels als terugval; meten via `advice_suggestions`; A/B test voor brede inzet | 4 |
| Te veel vertrouwen in de AI (automation bias) bij docenten | 2 | 2 | 4 | Uitleg per advies, feature importance via `/api/model`, AI geletterdheid voor docenten | 2 |

De drie risico's met de hoogste restscore pak ik als eerste aan voordat het systeem breed gebruikt wordt: echte
validatie met studenten, afspraken met Curio over het gebruik van de docentweergave, en blijven meten of het advies
gevarieerd is.

## 7. Privacy en een veilige ontwikkelomgeving (AVG)

* **Dataminimalisatie:** de AI service krijgt alleen leesprofiel en leeslijst, geen naam, e-mail of account id. Uit
  MongoDB leest hij alleen de catalogus (collectie `books`); hij schrijft alleen de geleerde synoniemen
  (`topic_synonyms`), dus woorden en geen gegevens van leerlingen. Bij PostgreSQL, waar de accounts staan, kan hij niet. In
  de dataset zijn administratieve kolommen verwijderd.
* **Pseudoniem:** studenten in de dataset hebben alleen een code (S001).
* **Doelbinding:** de data wordt alleen gebruikt voor leesadvies, niet voor beoordeling.
* **Profilering:** het advies is profilering in de zin van de AVG, maar zonder rechtsgevolg of vergelijkbaar effect
  (artikel 22 is niet van toepassing). Omdat het om jongeren gaat en om nieuwe technologie, adviseer ik Curio wel een DPIA
  te doen voordat het systeem met echte studenten draait.
* **Minderjarigen:** een deel van de studenten is 16 of 17. Extra reden om geen gevoelige kenmerken te gebruiken en het
  advies vrijblijvend te houden.
* **Geen data in git:** de ruwe en opgeschoonde data en het modelbestand staan in `.gitignore`. Op Render staat de dataset
  als secret file en wordt hij na het bouwen uit de image verwijderd.
* **Beveiliging:** de service is alleen bereikbaar voor de backend met een gedeelde sleutel (`X-API-Key`), geeft geen
  stack traces terug (problem details) en valideert alle invoer.
* **Bewaartermijn:** in de echte app bepaalt de opdrachtgever hoelang leesgeschiedenis bewaard wordt; het model heeft
  alleen de interacties nodig, niet wie de student is.

## 8. Ethisch kader

| Waarde | Risico | Maatregel in het prototype |
| --- | --- | --- |
| Autonomie | Student volgt blind het advies, of krijgt iets anders dan hij vroeg | Advies is een suggestie, de catalogus blijft vrij te doorzoeken; het advies toont alleen de soorten tekst die de student zelf koos; met *Niet voor mij* klikt hij een tip weg; veren en badges kunnen uit |
| Transparantie | Student snapt niet waarom | Bij elke aanbeveling vertelt Bo in een paar zinnen waarom het past, opgebouwd uit de kenmerken die het model echt gebruikte; de docent ziet ook de losse redenen |
| Diversiteit | Filterbubbel: steeds hetzelfde genre | Variatiestap (maximal marginal relevance) en een licht uitdagend niveau wordt beloond |
| Eerlijkheid | Slechter advies voor een groep | Notebook 06 meet de AUC per leesniveau, leeftijd en taalniveau; verschillen zijn klein, B1 en C1 iets lager |
| Populariteitsbias | Populaire boeken worden nog populairder | Populariteit is maar een van de kenmerken; catalogusdekking wordt gemeten (40% van de catalogus komt bij minstens één student in de top 5) |
| Menselijk toezicht | Fout advies zonder correctie | Docent ziet het advies en kan een titel op de leeslijst zetten; regels als terugval |
| Groei | Te makkelijk of te moeilijk | Materiaal meer dan een niveau boven de student wordt nooit aangeraden |

## 9. Human centered ontwerp

Hoe de uitleg werkt en waarom, staat in `docs/uitlegbaarheid.md`. Het ontwerpproces staat in `docs/design-thinking.md`.
In het kort:

* De student ziet per advies een kort verhaaltje van Bo, geen opsomming van kenmerken.
* De docent ziet in de docentweergave wat een student las en welke adviezen hij kreeg, met de uitleg erbij.
* Feedback van de student (op de leeslijst zetten, als gelezen markeren, een beoordeling) gaat terug naar het model als
  leesgeschiedenis, zodat het advies meebeweegt. Gelezen boeken komen niet meer terug in het advies.
* De app houdt bij of een boek via het advies of via de catalogus op de leeslijst kwam. Zo kan ik later met echte data
  meten of het advies helpt.
* Taal van de uitleg sluit aan bij niveau 2F: korte zinnen, geen vaktermen.

## Bronnen

* Verordening (EU) 2024/1689 (AI Act), artikel 4, 5, 6, 50 en bijlage III.
* [Council of the EU over het Digital Omnibus on AI (juli 2026)](https://eeas.europa.eu/delegations/chile/artificial-intelligence-council-gives-final-green-light-simplify-and-streamline-rules_en).
* [EPRS briefing Digital Omnibus on AI](https://www.europarl.europa.eu/RegData/etudes/BRIE/2026/782651/EPRS_BRI%282026%29782651_EN.pdf).
* [Universiteit Twente over PISA 2025 in Nederland (september 2026)](https://www.utwente.nl/nl/bms/nieuws/2026/9/1144409/de-nieuwe-pisa-cijfers-leerlingprestaties-in-exacte-vakken-gelijk-gebleven-leesvaardigheid-verder-gedaald).
* [Stichting Lezen, position paper rondetafel PISA 2025 (november 2026)](https://www.tweedekamer.nl/downloads/document?id=2026D57847).
* Algemene verordening gegevensbescherming (AVG), artikel 22 en 35.
