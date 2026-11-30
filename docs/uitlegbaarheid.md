# Uitlegbaarheid en maatschappelijke relevantie

Een leesadvies is alleen nuttig als de student het vertrouwt, en een docent kan er alleen het gesprek over voeren als hij
snapt waar het vandaan komt. Dit document beschrijft hoe de app uitlegt wat het model doet, voor wie, en waarom dat
belangrijk is.

## 1. Waarom uitlegbaarheid hier belangrijk is

* **Vertrouwen.** Een student die niet snapt waarom Bo een boek aanraadt, kiest het niet. Een uitleg die aansluit bij wat
  hij zelf heeft opgegeven ("je houdt van sport") laat zien dat er naar hem geluisterd is.
* **Regie bij de student.** Met een uitleg kan de student beoordelen of de reden klopt. Klopt hij niet ("ik vind sport
  helemaal niet leuk meer"), dan weet hij wat hij in zijn profiel moet aanpassen.
* **Leren lezen.** De uitleg noemt niveau en leestijd. Zo leert een student wat bij hem past, ook als hij later zelf in een
  bibliotheek zoekt.
* **Toezicht door de docent.** Een docent moet kunnen zien of het advies redelijk is, voordat hij het in een gesprek
  gebruikt. Zonder uitleg is het systeem een zwarte doos.
* **Wet en regels.** De AI Act vraagt AI geletterdheid van wie AI inzet (artikel 4). Uitleg in de app helpt docenten en
  studenten begrijpen wat het systeem wel en niet kan.

## 2. Wat de student ziet

| Oplossing | Waar | Waarom zo |
| --- | --- | --- |
| **Een verhaaltje van Bo per advies.** "Het gaat over vriendschap, en daar lees jij graag over. Het is een boek op 2F, precies jouw niveau, en met ongeveer 40 minuten leestijd past het in de tijd die je hebt." | Adviespagina | Een lijst met kenmerken voelt als een formulier. Een paar zinnen in de stem van Bo lezen makkelijker, ook op niveau 2F. |
| **Eerlijk als iets niet bij een interesse past.** Raakt een titel geen van je onderwerpen, dan zegt Bo dat: "Dit gaat over rechtsstaat en grondrechten. Dat staat niet bij je onderwerpen, maar misschien ontdek je er iets nieuws mee." Bo noemt alleen een onderwerp als het in de tekst staat of als een woord met dezelfde betekenis erin staat. | `explain.py` | Een uitleg die een verband suggereert dat er niet is, kost meer vertrouwen dan hij oplevert. |
| **De uitleg komt uit het model zelf.** Elke zin hoort bij een kenmerk dat het model echt gebruikte: overeenkomst met een interesse, niveauverschil, leestijd, gelijkenis met eerdere favorieten, smaak van vergelijkbare lezers. | `explain.py` | Een generatief taalmodel zou mooie, maar mogelijk verzonnen redenen kunnen geven. Deze uitleg kan niet liegen over de reden. |
| **Eerlijk over moeilijkheid en lengte.** "Net iets uitdagender dan 2F en dus goed om van te groeien", "al is het langer dan je wilde, in ongeveer 5 keer heb je het uit". | Verhaaltje | Ook een minder passend punt wordt benoemd, zodat de student niet verrast wordt. |
| **Synoniemen in de taal van de student.** Kiest een student *kunstmatige intelligentie* en heeft een artikel het thema *AI*, dan zegt Bo "het gaat over kunstmatige intelligentie", niet "AI". | `synonyms.py`, `explain.py` | De uitleg sluit aan bij de woorden die de student zelf koos. |
| **Sterren van vergelijkbare leerlingen.** "Leerlingen met een profiel zoals jij gaven dit gemiddeld 4,5 van de 5 sterren." | Verhaaltje (backend) | Sociale bevestiging, en de student ziet dat zijn eigen sterren ook anderen helpen. |
| **Bo zegt het als hij offline is.** "Ik ben even offline, dus deze tips komen van vaste regels." | Adviespagina | Transparant over wanneer het advies niet van AI komt. |
| **Bo is een AI en kan het mis hebben.** Vaste zin onder het advies, plus "Over Bo" in het profiel: wat Bo is, dat hij geen naam of e-mail ziet, dat de docent het advies kan zien. | Adviespagina, profiel | AI geletterdheid voor studenten, in hun eigen taal. |
| **Zeggen dat een tip niet past.** Met *Niet voor mij* klikt de student een tip weg, met een optionele reden. Bo bevestigt het ("Oké, deze laat ik voortaan weg") en de tip komt niet terug. Een misklik is ongedaan te maken. | Adviespagina | De student heeft regie, en de uitleg werkt twee kanten op: Bo legt uit, de student legt uit wat er niet klopte. |
| **Waarom een titel niet meer verschijnt.** "Bo laat geen titels zien die al op je leeslijst staan." | Adviespagina | De student snapt waarom het advies verandert. |

## 3. Wat de docent ziet

* **Hetzelfde advies als de student, met dezelfde uitleg**, op de pagina van de leerling. Zo kan de docent het gesprek
  voeren over waarom een titel getipt is.
* **De losse redenen** achter elk advies zitten in de API (`reasons`), naast het verhaaltje.
* **Wat niet aansloeg.** De statistieken tonen hoe vaak tips met *Niet voor mij* werden weggeklikt en waarom (te moeilijk,
  te lang, onderwerp, al gelezen). Zo ziet de docent waar het advies mist.
* **Wie aandacht nodig heeft.** De leerlingenlijst zet leerlingen die 14 dagen of langer niets deden bovenaan.
* **Helpt het advies?** Op de leerlingenpagina ziet de docent hoeveel tips van Bo op een leeslijst kwamen, hoeveel daarvan
  gelezen zijn en hoe ze beoordeeld werden, apart voor het AI model en de vaste regels. Zo is het effect van de AI zelf ook
  uitlegbaar: niet "vertrouw het model", maar "kijk wat het doet".
* **Wat weegt het zwaarst?** `GET /api/model` geeft de feature importance van het random forest, met Nederlandse namen. Het
  niveau, het genre, de populariteit, het soort tekst en de gelijkenis met eerdere favorieten wegen het zwaarst.

## 4. Uitleg voor de ontwikkelaar en de opdrachtgever

* De notebooks laten stap voor stap zien hoe het model tot stand komt: de data (01 tot 03), de deelmodellen (04 en 05),
  de keuze van het model met feature importance, permutation importance, een beslisboom als uitleg en kalibratie (06),
  de tuning (08) en voorbeelden van advies met uitleg (07).
* Notebook 06 meet of het model voor elke groep (leesniveau, leeftijd, taalniveau) even goed werkt.

## 5. Maatschappelijke kant

* **Leesvaardigheid en kansengelijkheid.** In PISA 2025 kon 39% van de Nederlandse 15-jarigen niet goed genoeg lezen om
  mee te doen in de samenleving. Een advies dat lezen leuker maakt, is daar een klein stukje van de oplossing. Juist MBO en
  NT2 studenten hebben daar baat bij.
* **Geen filterbubbel.** Een recommender kan iemand steeds hetzelfde laten lezen. De variatiestap verlaagt met een derde hoe sterk de
  vijf titels op elkaar lijken, zonder dat het advies minder raak wordt (notebook 08). De catalogus blijft altijd vrij te
  doorzoeken.
* **Geen oordeel over de student.** Het systeem voorspelt geen niveau en geeft geen cijfer. Het leesniveau geeft de student
  zelf op. Daarmee blijft het een hulpmiddel en geen beoordelaar (zie de risicoanalyse in `docs/ai-verantwoording.md`).
* **Privacy van jongeren.** Het model ziet geen naam, e-mail of id en geen gevoelige kenmerken zoals afkomst of thuistaal.
* **Menselijke regie.** De student beslist wat hij leest, en het advies volgt zijn keuzes: wie alleen boeken wil, krijgt boeken, de docent kan bijsturen door zelf een titel op de leeslijst te
  zetten, en als de AI uitvalt nemen begrijpelijke regels het over.

## 6. Wat nog beter kan

* De redenen bij *Niet voor mij* gaan nu alleen als *afgewezen* naar het model. Met genoeg echte data kan het model ook
  leren van de reden zelf (een tip die te moeilijk was, zegt iets anders dan een onderwerp dat niet aanspreekt).
* De uitleg is getest met mijn eigen ogen, niet met studenten op niveau 2F. Een korte test met een paar studenten
  (begrijpen ze de zinnen, vertrouwen ze het advies meer dan zonder uitleg?) is de volgende stap.
