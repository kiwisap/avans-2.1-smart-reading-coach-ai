# Gebruikersgericht ontwerp: design thinking

Dit document beschrijft hoe de gebruiker het ontwerp van Smart Reading Coach heeft bepaald, langs de vijf stappen van
design thinking: empathize, define, ideate, prototype en test. Het is een levend document: na elke testronde komt er een
iteratie bij.

> **Nog invullen voor de presentatie.** Waar `[invullen]` staat, horen echte gegevens uit gesprekken of tests met
> gebruikers: wie, wanneer, wat ze zeiden. Verzin hier niets; een rubric beoordelaar vraagt ernaar.

## 1. Empathize: wie zijn de gebruikers?

Bronnen: de opdracht van het Lectoraat Digitale Didactiek, de dataset (100 studentprofielen, 2000 interacties), de
feedback op LU1 en `[invullen: gesprekken of observaties met studenten en docenten, met datum]`.

**Persona 1: Samira, 17, MBO niveau 2, leesniveau 2F.** Leest alleen als het moet. Haakt af bij lange of moeilijke teksten.
Houdt van verhalen over vriendschap en van sport. Zit veel op haar telefoon.
*Behoefte:* snel iets vinden dat kort genoeg en leuk is, zonder te hoeven zoeken.

**Persona 2: Andriy, 24, NT2 student, taalniveau B1.** Leest graag over techniek en maatschappij, maar het Nederlands
kost hem moeite. Teksten voor zijn taalniveau voelen vaak kinderachtig.
*Behoefte:* teksten over onderwerpen voor volwassenen, op een niveau dat hij aankan.

**Persona 3: Linda, docent Nederlands.** Heeft dertig studenten en weinig tijd. Wil weten wie er leest en wie niet, en
een gesprek kunnen voeren over wat iemand leest.
*Behoefte:* snel overzicht per student, en kunnen zien of het advies helpt.

Wat de data liet zien (notebook 01): 70% van de interacties is niet positief; *niet afgemaakt* is de meest voorkomende
interactie. Te moeilijk materiaal wordt bijna altijd afgewezen, en studenten noemen interesses die de catalogus met
andere woorden beschrijft.

## 2. Define: wat is het probleem precies?

**Point of view.** Een MBO of NT2 student die weinig leest, heeft een snelle en betrouwbare manier nodig om teksten te
vinden die passen bij zijn interesses en niveau, omdat hij anders afhaakt voordat hij iets leuks gevonden heeft.

**Hoe kunnen we...**

* ...een student binnen een minuut een eerste passend advies geven, ook als hij nog niets gelezen heeft?
* ...uitleggen waarom een tekst past, in taal die een student op 2F begrijpt?
* ...lezen leuk maken voor iemand die lezen saai vindt?
* ...een docent laten zien of het advies werkt, zonder dat het een beoordeling wordt?

## 3. Ideate: welke opties zijn overwogen?

| Vraag | Opties | Gekozen en waarom |
| --- | --- | --- |
| Hoe komt het advies tot stand? | Vaste regels; content based; collaborative filtering; hybride model; een taalmodel (chatbot) | Hybride model met regels als terugval: het beste advies (notebook 06), uitlegbaar, en een taalmodel kan titels verzinnen |
| Hoe leg je het advies uit? | Geen uitleg; een score; een lijst met redenen; een kort verhaaltje | Verhaaltje van Bo, de losse redenen blijven beschikbaar voor de docent |
| Hoe begin je als nieuwe student? | Leeg advies; een lang formulier; een spel met vragen | Na registreren een leesprofiel als spel met Bo, met een knop om het over te slaan |
| Hoe maak je het leuk? | Geen beloning; punten; veren en badges | Veren (Bo is een uil) en badges, zichtbaar bovenin, verdiend met lezen |
| Hoe ziet de docent het? | Cijfers per student; ranglijst; overzicht per student met advies en leeslijst | Overzicht per student en statistieken over het advies, geen ranglijst (geen beoordeling) |

## 4. Prototype

* **LU1:** proof of concept met catalogus, leesprofiel en advies op basis van vaste regels.
* **LU2:** AI model als eigen service, gekoppeld aan de app, met Bo als gezicht van de AI.

## 5. Test en iteraties

Per iteratie: wat er niet goed ging, waar dat vandaan kwam, wat ik heb veranderd en hoe ik weet dat het beter is.

| # | Wat ging er mis? | Aanleiding | Wat is er veranderd | Effect |
| --- | --- | --- | --- | --- |
| 1 | Nieuwe studenten kregen meteen een adviespagina zonder profiel, en het profielformulier was saai | `[invullen: bijvoorbeeld feedback LU1 of test met studenten]` | Na registreren een leesprofiel als spel met Bo, stap voor stap, met een knop om het over te slaan | `[invullen]` |
| 2 | De uitleg bij een advies was een opsomming van kenmerken en las als een formulier | `[invullen]` | Een kort verhaaltje in de stem van Bo, uit dezelfde kenmerken | `[invullen]` |
| 3 | Gelezen boeken bleven in het advies staan, het advies voelde statisch | `[invullen]` | Titels op de leeslijst komen nooit meer in het advies; het advies verandert met wat de student doet | `[invullen]` |
| 4 | Er was weinig reden om terug te komen | `[invullen]` | Veren en badges; na het lezen vraagt Bo om sterren, en die sterren helpen het advies voor vergelijkbare studenten | `[invullen]` |
| 5 | Het profielpaneel werd te vol: niet meer duidelijk wat waar stond | `[invullen]` | Instellingen in een tweede paneel, "Over Bo" en "Over de app" inklapbaar en als kleine footer | `[invullen]` |
| 6 | Studenten konden zichzelf aan een docent koppelen, dat gaf verwarring | `[invullen]` | Docenten koppelen zichzelf aan studenten; de student ziet alleen wie gekoppeld is | `[invullen]` |
| 7 | Interesses als *kunstmatige intelligentie* vonden geen materiaal, omdat de catalogus *AI* zegt | Eigen test met de adviezen uit notebook 07 | Synoniemen geleerd uit een woordenboek (Open Multilingual Wordnet) | Artikelen over AI komen nu in het advies; de hitrate@5 steeg (notebook 08) |
| 8 | De inlog- en registratiepagina's waren kaal | `[invullen]` | Bo reageert op wat de student invult | `[invullen]` |
| 9 | Een student die inlogde op een docentpagina zag een lege pagina; de navigatie verdween bij scrollen; het instellingenpaneel schokte | Eigen test | Doorsturen naar de catalogus, vaste navigatiebalk, rustigere animatie | Opgelost, e2e test toegevoegd |
| 10 | Een student die alleen boeken wilde en "voor werk of studie" las, kreeg online artikelen, met uitleg als "dit gaat over rechtsstaat, ik denk dat het goed bij je past" | Eigen test op de live app | Het advies toont alleen de gekozen soorten tekst (zolang er genoeg zijn); Bo noemt een onderwerp alleen als het echt in de tekst staat en zegt het eerlijk als een titel buiten je onderwerpen valt | Alleen boeken in het advies; de prijs (twee treffers op de testdata) staat in notebook 08 |

**Wat ik nog wil testen** (een korte test met 3 tot 5 studenten is genoeg om de grootste problemen te vinden):

1. Begrijpen studenten op niveau 2F het verhaaltje van Bo, en vertrouwen ze het advies daardoor meer?
2. Lukt het om zonder hulp binnen twee minuten een profiel in te vullen en een titel op de leeslijst te zetten?
3. Motiveren de veren en badges, of vinden studenten van 18 jaar en ouder het kinderachtig?
4. Vindt een docent in de docentweergave binnen een minuut wat een student las en wat Bo aanraadt?

Per test noteer ik: taak, gelukt ja of nee, tijd, wat de student hardop zei, en wat ik daarna verander.
