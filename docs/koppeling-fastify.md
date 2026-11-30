# Koppeling met de Fastify backend

De koppeling zit in `smart-reading-coach-api`: `src/advice/aiClient.ts` (de client), `src/plugins/ai.ts` (configuratie en
de wake up ping bij het opstarten) en `src/services/adviceService.ts` (AI advies met de regels als vangnet). Hieronder staat
hoe die werkt en welk contract de twee services met elkaar hebben.

## Architectuur

```
React (smart-reading-coach)  ->  Fastify (smart-reading-coach-api)  ->  FastAPI (smart-reading-coach-ai)
                                       |                                      |
                               PostgreSQL + MongoDB  <-------------  catalogus lezen, synoniemen schrijven
```

De frontend praat nooit direct met het model. Fastify blijft verantwoordelijk voor inloggen, rollen en data, en stuurt
alleen wat het model nodig heeft: het leesprofiel en de leeslijst. **Geen naam, e-mail of gebruikers id** gaat naar de AI
service.

## Wat stuurt Fastify?

`POST {AI_SERVICE_URL}/api/recommendations` met header `X-API-Key: {AI_API_KEY}`:

```json
{
  "profile": {
    "languageLevel": "2F",
    "materialTypes": ["boek"],
    "topics": ["vriendschap", "sport"],
    "desiredLength": "medium",
    "readingGoal": "enjoyment"
  },
  "history": [
    { "key": "heartstopper 2|alice oseman|boek", "status": "read", "rating": 5 },
    { "key": "de fout|elle kennedy|boek", "status": "unread" }
  ],
  "count": 5
}
```

* `profile` is `ProfileData` uit `src/profile/profileOptions.ts`. De service controleert alleen de vorm van
  `languageLevel` (`2F`, `3F+`, `2F-3F`); materiaaltypes en onderwerpen die het model niet kent, worden genegeerd in plaats
  van geweigerd. Welke types en genres het model kent, staat in `GET /api/model`.
* `history` komt uit de leeslijst. Fastify zoekt bij elk `bookId` het `key` veld van het boek in MongoDB op. `status` is
  `read` of `unread` zoals in de app, of `dismissed` voor een tip die de leerling met *Niet voor mij* wegklikte; de
  service zet die om naar de interactietypes uit de dataset (*gelezen*, *opgeslagen* en *afgewezen*). Een afgewezen
  titel komt niet meer terug en telt als negatief signaal. Een interactietype uit de dataset zelf (`geliket`, `afgewezen`, ...) mag ook. `rating` (1 tot 5) is
  optioneel: dat zijn de sterren die de leerling gaf nadat Bo ernaar vroeg.
* `count` is 3 tot 5.

Twee velden uit het profiel bestaan niet in de dataset en worden daarom in `api/mapping.py` vertaald: `desiredLength`
naar een aantal minuten (hoe lang *kort* en *middel* zijn, leert het model uit de leestijden in de catalogus) en
`readingGoal` naar een genre (*plezier* naar fictie, *leren* en *werk* naar informatief). Dat
zijn afspraken tussen de app en het model, geen catalogusdata. Kent het model zo'n genre niet, dan valt die voorkeur weg.

## Wat krijgt Fastify terug?

```json
{
  "modelVersion": "2.1.0",
  "recommendations": [
    {
      "catalogCode": "CAT-00120",
      "key": "heartstopper 3|alice oseman|boek",
      "title": "Heartstopper 3",
      "author": "Alice Oseman",
      "type": "boek",
      "genre": "fictie",
      "level": "2F",
      "score": 0.89,
      "reasons": [
        "Het gaat over vriendschap, iets waar je interesse in hebt.",
        "Het niveau (2F) past precies bij jouw leesniveau (2F).",
        "Het is een boek, het soort tekst dat je graag leest."
      ],
      "motivation": "Het gaat over vriendschap, en daar lees jij graag over. Het is een boek op 2F, precies jouw niveau, en al is het langer dan je wilde, in ongeveer 4 keer heb je het uit."
    }
  ]
}
```

* `motivation` is het verhaaltje van Bo dat de leerling op de adviespagina ziet.
* `reasons` zijn de losse redenen erachter. Fastify geeft ze door in de `SuggestionDto`, zodat ze beschikbaar blijven.
* Hebben leerlingen met een vergelijkbaar profiel de titel hoog beoordeeld, dan plakt Fastify daar zelf een zin over achter
  de `motivation`. Die ratings staan in PostgreSQL en de AI service ziet ze niet.

`key` maak ik op dezelfde manier als `buildKey` in `src/catalog/normalizeRow.ts` (titel, auteur en type, kleine letters,
zonder accenten). Fastify zoekt het boek in MongoDB op met dat `key`. Adviezen waarvan de key niet in MongoDB staat,
slaat Fastify over; blijven er minder dan drie over, dan geven de regels het advies.

## Dezelfde catalogus

De backend en het model gebruiken dezelfde MongoDB. `npm run import:catalog` slaat bij elk boek de originele rijen uit de
spreadsheet op in het veld `sources` (een titel die twee keer in de sheet staat, krijgt beide rijen, omdat de interacties
naar beide catalogus codes kunnen verwijzen). Het model leest die rijen en schoont ze op dezelfde manier op als de sheet.
`sources` komt nooit in een antwoord van de API.

Na de import vraagt het script de AI service om een nieuw model (`POST /api/admin/retrain`), als `AI_SERVICE_URL` in de
`.env` van de backend staat. Het model leert daarbij ook welke types, genres en talen er zijn, dus een nieuw type hoeft
niet in de code van het model te worden toegevoegd.

## Synoniemen

Na elke training schrijft het model de geleerde synoniemen naar de collectie `topic_synonyms`:

```json
{
  "term": "maatschappij",
  "related": [
    { "term": "samenleving", "relation": "synonym" },
    { "term": "cultuur", "relation": "narrower" }
  ],
  "source": "wordnet",
  "modelVersion": "2.1.0",
  "updatedAt": "2026-11-26T21:40:00Z"
}
```

De regels van de backend (`advice/scoring.ts`) gebruiken die: een onderwerp past ook bij een boek met een gerelateerd thema.
Bo noemt in het verhaaltje het onderwerp dat de leerling zelf koos. Is de collectie leeg, omdat het model nog nooit op deze
database trainde, dan matchen de onderwerpen gewoon exact.

## Variabelen in de `.env` van de backend

| Variabele | Betekenis | Voorbeeld |
| --- | --- | --- |
| `AI_SERVICE_URL` | Adres van deze service, leeg is alleen regels | `http://localhost:8000` |
| `AI_API_KEY` | Gedeeld geheim, gelijk aan `AI_API_KEY` in deze service | lange willekeurige waarde |
| `AI_TIMEOUT_MS` | Hoe lang de backend wacht voordat de regels het overnemen | `3000` |

Bij `npm run import:catalog` gebruikt het script dezelfde `AI_SERVICE_URL` en `AI_API_KEY` om om een nieuw model te vragen.
Wie lokaal de catalogus van Atlas importeert, zet daar dus het adres van de AI service op Render in.

## Lokaal testen

```bash
# Terminal 1, in smart-reading-coach-ai
uvicorn api.main:app --port 8000

# Terminal 2
curl -X POST http://localhost:8000/api/recommendations -H "content-type: application/json" \
  -d "{\"profile\": {\"languageLevel\": \"2F\", \"topics\": [\"vriendschap\"]}}"
```
