# Gebruikersgericht ontwerp: design thinking

Dit document beschrijft hoe de gebruiker het ontwerp van Smart Reading Coach heeft bepaald, langs de vijf stappen van
design thinking: empathize, define, ideate, prototype en test. Het is een levend document: na elke testronde komt er een
iteratie bij.

> **Over de kolom *Effect*.** Die laat zien dat een wijziging werkt zoals bedoeld, met de test die dat controleert. Of
> gebruikers het ook beter vinden, moet de test met echte gebruikers in hoofdstuk 7 uitwijzen.

## 1. Empathize: wie zijn de gebruikers?

Bronnen: de opdracht van het Lectoraat Digitale Didactiek, de dataset (100 studentprofielen, 2000 interacties), de
feedback op LU1, het feedbackgesprek over het UI/UX ontwerp (LU3) en onze eigen tests tijdens het bouwen.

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
| 1 | Nieuwe studenten kregen meteen een adviespagina zonder profiel, en het profielformulier was saai | Feedbackgesprek over het UI/UX ontwerp (LU3): maak het meer een spel. Bo als gids is ons eigen idee | Na registreren een leesprofiel als spel met Bo, stap voor stap, met een knop om het over te slaan (26 november) | Een nieuwe student komt via het spel direct bij een advies, of slaat het over en vult het profiel later in (e2e: `onboarding.spec.ts`) |
| 2 | De uitleg bij een advies was een opsomming van kenmerken en las als een formulier | Eigen idee | Een kort verhaaltje in de stem van Bo, uit dezelfde kenmerken (26 november) | Elke tip heeft een verhaal van Bo; de losse redenen blijven voor de docent (test: `adviceService.test.ts`) |
| 3 | Gelezen boeken bleven in het advies staan, het advies voelde statisch | Eigen test tijdens het bouwen | Titels op de leeslijst komen nooit meer in het advies; het advies verandert met wat de student doet | Gelezen titels en titels op de leeslijst komen niet meer terug, ook niet als het model ze voorstelt (tests: `adviceService.test.ts`) |
| 4 | Er was weinig reden om terug te komen | Feedbackgesprek over het UI/UX ontwerp (LU3): maak het meer een spel | Veren en badges; na het lezen vraagt Bo om sterren, en die sterren helpen het advies voor vergelijkbare studenten (26 november) | Sterren van vergelijkbare studenten tillen een titel op of laten hem weg (tests: `adviceService.test.ts`, `progressService.test.ts`) |
| 5 | Het profielpaneel werd te vol: niet meer duidelijk wat waar stond | Eigen test tijdens het bouwen | Instellingen in een tweede paneel, "Over Bo" en "Over de app" inklapbaar en als kleine footer (26 november) | Naam, wachtwoord, e-mail en account verwijderen werken vanuit het eigen paneel (e2e: `settings.spec.ts`) |
| 6 | Studenten konden zichzelf aan een docent koppelen, dat gaf verwarring | Eigen test tijdens het bouwen | Docenten koppelen zichzelf aan studenten; de student ziet alleen wie gekoppeld is (26 november) | Een docent ziet alleen gekoppelde studenten, de student ziet wie hem volgt (tests: `teacherService.test.ts`, e2e: `teacher.spec.ts`) |
| 7 | Interesses als *kunstmatige intelligentie* vonden geen materiaal, omdat de catalogus *AI* zegt | Eigen test met de adviezen uit notebook 07 | Synoniemen geleerd uit een woordenboek (Open Multilingual Wordnet) | Artikelen over AI komen nu in het advies; de hitrate@5 steeg (notebook 08) |
| 8 | De inlog- en registratiepagina's waren kaal | Eigen idee | Bo reageert op wat de student invult (26 november) | De pagina's blijven toegankelijk (e2e: `accessibility.spec.ts`, `auth.spec.ts`); of studenten ze prettiger vinden, volgt uit de test in hoofdstuk 7 |
| 9 | Een student die inlogde op een docentpagina zag een lege pagina; de navigatie verdween bij scrollen; het instellingenpaneel schokte | Eigen test | Doorsturen naar de catalogus, vaste navigatiebalk, rustigere animatie | Opgelost, e2e test toegevoegd |
| 10 | Een student die alleen boeken wilde en "voor werk of studie" las, kreeg online artikelen, met uitleg als "dit gaat over rechtsstaat, ik denk dat het goed bij je past" | Eigen test op de live app | Het advies toont alleen de gekozen soorten tekst (zolang er genoeg zijn); Bo noemt een onderwerp alleen als het echt in de tekst staat en zegt het eerlijk als een titel buiten je onderwerpen valt | Alleen boeken in het advies; de prijs (één treffer op de testdata) staat in notebook 08 |

## 6. Persona walkthrough: Samira, Andriy en Linda

Na iteratie 10 ben ik met elke persona stap voor stap door de app gelopen, van registreren tot het advies en de
docentweergave (een *cognitive walkthrough*). Per stap stelde ik de vraag: wat wil deze persona hier doen, ziet hij hoe
dat moet, en wat gebeurt er als het tegenvalt? Ik gebruikte de live app, de teksten in `nl.json` en dezelfde profielen
in het model (`model.recommend`).

> Een walkthrough met persona's is geen gebruikerstest. De persona's zijn gebaseerd op de opdracht en de data, niet op
> gesprekken. De bevindingen hieronder zijn daarom aannames die de echte test (hoofdstuk 7) moet bevestigen of
> weerleggen.

### Bevindingen

| Persona | Moment in de app | Wat er gebeurde | Waarom dat een probleem is |
| --- | --- | --- | --- |
| Samira | Profiel: onderwerpen *jongeren* en *vriendschap*, lengte *Lekker tussendoor (een kort verhaal of een dun boek)* | Het advies bevatte boeken die "in ongeveer 9 keer" uit zijn: geen enkel boek paste bij *middel*. *Middel* stond vast op 90 minuten, en het dunste boek in de catalogus duurt al 100 minuten | Ze kiest bewust iets korts en krijgt een dik boek: precies het moment waarop ze afhaakt |
| Samira | Advies | Nadat de lengte klopte, ging geen van de vijf boeken over haar onderwerpen. De scores lagen zo dicht bij elkaar dat het model ze niet uit elkaar kon houden | "Waar word jij blij van?" was voor niets; het advies voelt niet persoonlijk |
| Samira | Advies | Een tip die ze niet wil, blijft staan tot ze hem op de leeslijst zet. Ze kan niet zeggen dat iets niet bij haar past | Geen regie, en het model leert niet van wat ze niet wil |
| Andriy | Profiel: leesniveau | De keuzes zijn 2F, 3F en 3F+. Als NT2 student kent hij zijn taalniveau (B1), niet de F niveaus | Hij gokt zijn niveau, en een verkeerd niveau geeft te moeilijk of te makkelijk advies |
| Andriy | Overal | Veren, badges en "+15 veren" bij elke knop. Voor een volwassene kan dat kinderachtig voelen | Hij neemt de app minder serieus, terwijl het advies juist voor hem bedoeld is |
| Linda | Leerlingen | De lijst laat alleen zien of een profiel is ingevuld. Wie leest en wie niet, ziet ze pas als ze elke leerling apart opent | Met dertig leerlingen kost dat te veel tijd; ze mist juist de leerlingen die afhaken |
| Linda | Statistieken | Ze ziet wat er op de leeslijsten kwam, maar niet wat leerlingen níet wilden en waarom | Ze kan het advies niet bijsturen of het gesprek erover voeren |

### Wat er veranderd is (iteratie 11 tot en met 16)

| # | Voor wie | Wat is er veranderd | Waar | Effect |
| --- | --- | --- | --- | --- |
| 11 | Samira | Hoe lang *kort* en *middel* zijn, leert het model nu uit de leestijden in de catalogus: *kort* is de langste korte tekst, *middel* een dun boek (het eerste kwart van de lange teksten) | AI: `vocabulary.learn_lengths` | Bij *middel* passen nu dunne boeken; komen er dunnere boeken bij, dan schuift de grens mee |
| 12 | Samira | Titels over een eigen onderwerp krijgen een kleine voorsprong als het model twijfelt | AI: `topic_bonus`, notebook 08 | Van 49% naar 59% van de titels over een eigen onderwerp, zonder treffers te verliezen. Samira krijgt nu vijf boeken over vriendschap of jongeren |
| 13 | Samira | Knop *Niet voor mij* bij elke tip, met een optionele reden (te moeilijk, te lang, onderwerp spreekt me niet aan, al gelezen) en *Ongedaan maken* | Frontend, API (`/advice/:bookId/dismissal`), AI | De tip komt nooit terug, en het model krijgt hem als *afgewezen*: hetzelfde signaal als in de dataset |
| 14 | Andriy | Bij elk leesniveau staat het bijpassende taalniveau: 2F is A2 of B1, 3F is B2, 3F+ is C1 | Frontend: onboarding en profiel | Een NT2 student kiest op een niveau dat hij kent |
| 15 | Andriy | Een schakelaar *Laat veren en badges zien* in het profiel. Uit: geen veren, badges en meldingen meer, maar ze worden nog wel verdiend | Frontend | Wie het spel niet wil, ziet een rustige app; wie het later wel wil, heeft niets gemist |
| 16 | Linda | De leerlingenlijst toont per leerling: gelezen, op de leeslijst, veren en wanneer hij voor het laatst iets deed. Wie 14 dagen of langer niets deed (of nog nooit), staat bovenaan met *Aandacht nodig*. De statistieken tonen hoe vaak tips werden weggeklikt en waarom | API, frontend | In één oogopslag zien wie hulp nodig heeft, en waarom tips niet aanslaan |

### Voor en na

Alle wijzigingen van deze ronde staan per project op de branch `feature/design-thinking`. `master` is de situatie
ervoor. Zo is per iteratie te laten zien wat er veranderde:

| Scenario | Voor (`master`) | Na (`feature/design-thinking`) |
| --- | --- | --- |
| Samira: 2F, boeken, *jongeren* en *vriendschap*, *Lekker tussendoor* | Vijf boeken, en volgens Bo is geen enkel boek kort genoeg ("in ongeveer 9 keer heb je het uit") | Vijf boeken over vriendschap of jongeren. Eén is dun genoeg voor *middel*, de andere zijn in ongeveer 2 keer uit |
| Samira klikt een tip weg | Niet mogelijk | De tip verdwijnt, Bo vraagt waarom, en hij komt niet terug |
| Andriy kiest zijn leesniveau | "Rustig aan: korte zinnen en makkelijke woorden (2F)" | "... (2F, taalniveau A2 of B1)", met uitleg voor NT2 studenten |
| Andriy wil geen spel | Veren en badges altijd zichtbaar | Uit te zetten in zijn profiel |
| Linda opent *Leerlingen* | Naam, e-mail, profiel ingevuld | Plus gelezen, op de leeslijst, veren, laatst actief; wie aandacht nodig heeft staat bovenaan |

## 7. Wat ik nog wil testen met echte gebruikers

Een korte test met 3 tot 5 studenten en 1 of 2 docenten is genoeg om de grootste problemen te vinden. De vragen
komen uit de walkthrough:

1. Begrijpen studenten op niveau 2F het verhaaltje van Bo, en vertrouwen ze het advies daardoor meer?
2. Lukt het om zonder hulp binnen twee minuten een profiel in te vullen en een titel op de leeslijst te zetten?
3. Motiveren de veren en badges, of vinden studenten van 18 jaar en ouder het kinderachtig? Zetten ze het spel uit?
4. Gebruiken studenten *Niet voor mij*, en welke reden geven ze het vaakst?
5. Vindt een docent in de docentweergave binnen een minuut wie aandacht nodig heeft, wat die student las en wat Bo
   aanraadt?

Per test noteer ik: taak, gelukt ja of nee, tijd, wat de student hardop zei, en wat ik daarna verander.
