# Technische integratie van het AI model

Dit document laat zien hoe het model, de API's en de data samenwerken, en waarom ik het zo heb opgezet. Het is de basis
voor het technische deel van de presentatie. De diagrammen zijn Mermaid en worden op GitHub als plaatje getoond.

## 1. Overzicht

Drie losse projecten, elk met een eigen taak:

| Project | Techniek | Taak |
| --- | --- | --- |
| `smart-reading-coach` | React 19, Vite, Bootstrap | Wat de student en de docent zien |
| `smart-reading-coach-api` | Fastify 5, TypeScript, PostgreSQL (Drizzle), MongoDB | Inloggen, rollen, profielen, leeslijsten, catalogus, advies |
| `smart-reading-coach-ai` | Python, scikit-learn, FastAPI | Het model: trainen, aanbevelen, uitleggen |

```mermaid
flowchart LR
    subgraph Browser
        FE["React frontend<br/>adviespagina, leeslijst, docentweergave"]
    end
    subgraph Backend["Fastify API"]
        AS["adviceService"]
        RULES["regels (scoring.ts)<br/>terugval"]
        AIC["aiClient<br/>timeout, API sleutel"]
    end
    subgraph AI["AI service (FastAPI)"]
        REC["/api/recommendations"]
        MODEL["HybridRecommender<br/>random forest + TF-IDF + item KNN"]
        TRAIN["training<br/>na import en bij opstarten"]
    end
    PG[("PostgreSQL<br/>accounts, profielen,<br/>leeslijsten, sterren")]
    MG[("MongoDB<br/>catalogus (books),<br/>synoniemen")]
    XLSX[["dataset opdrachtgever<br/>studenten en interacties"]]

    FE -- "REST + JWT" --> AS
    AS --> AIC
    AS --> RULES
    AS --> PG
    AS --> MG
    AIC -- "REST + X-API-Key<br/>profiel en leeslijst (keys)" --> REC
    REC --> MODEL
    TRAIN -- "catalogus lezen" --> MG
    TRAIN -- "synoniemen schrijven" --> MG
    XLSX --> TRAIN
    TRAIN --> MODEL
```

**Waarom een losse AI service?** Het model is in Python geschreven, waar de data science bibliotheken zitten
(pandas, scikit-learn, NLTK). De backend is TypeScript. Een eigen service met een REST API houdt die werelden gescheiden:
het model kan opnieuw getraind of vervangen worden zonder dat de backend verandert, zolang het contract
(`docs/koppeling-fastify.md`) gelijk blijft. Het nadeel is een extra netwerkstap; die vang ik op met een timeout en een
terugval op regels.

**Waarom twee databases?** De catalogus heeft wisselende velden (boeken hebben een genre, artikelen alleen thema's) en is
alleen lezen: dat past bij MongoDB. Accounts, profielen en leeslijsten hebben sterke relaties en moeten kloppen
(foreign keys, unieke combinaties): dat past bij PostgreSQL. De AI service mag alleen bij de catalogus.

## 2. Een advies opvragen

```mermaid
sequenceDiagram
    actor S as Student
    participant FE as Frontend
    participant API as Fastify API
    participant PG as PostgreSQL
    participant MG as MongoDB
    participant AI as AI service

    S->>FE: opent "Advies van Bo"
    FE->>API: GET /api/advice (JWT)
    API->>PG: leesprofiel, leeslijst, weggeklikte tips, sterren van vergelijkbare leerlingen
    API->>MG: keys van de titels op de leeslijst en de weggeklikte tips
    API->>AI: POST /api/recommendations (profiel, geschiedenis als keys, count 5)
    alt AI antwoordt op tijd
        AI-->>API: 5 titels met score, redenen en verhaaltje
        API->>MG: titels opzoeken op key
        API->>API: leeslijst en slecht beoordeelde titels eruit, zin over sterren erbij
    else timeout, fout of te weinig bekende titels
        API->>MG: kandidaten op niveau en onderwerp
        API->>API: regels scoren en verhaaltje maken
    end
    API->>PG: getoonde tips bewaren (advice_suggestions)
    API-->>FE: suggesties + bron (ai of rules)
    FE-->>S: kaarten met het verhaaltje van Bo
```

Wat ik hierbij bewust zo gekozen heb:

* **Geen persoonsgegevens naar het model.** De backend stuurt het profiel en de leeslijst als catalogus keys, geen naam,
  e-mail of id. Het model heeft die niet nodig (dataminimalisatie, AVG artikel 5).
* **Altijd een advies.** De AI service kan slapen (gratis Render plan) of uitvallen. Na `AI_TIMEOUT_MS` nemen de regels
  het over en zegt Bo eerlijk dat hij even offline is. Dat is het *circuit breaker* idee in zijn simpelste vorm.
* **Het contract wordt gecontroleerd.** `aiClient` keurt een antwoord af dat niet de verwachte vorm heeft, en fouten van
  beide services zijn *problem details* (RFC 9457), zodat ze op dezelfde manier worden afgehandeld.
* **Het advies verandert mee.** Titels op de leeslijst en tips die de student met *Niet voor mij* wegklikte komen nooit
  terug; een weggeklikte tip gaat als *afgewezen* naar het model. Sterren van vergelijkbare leerlingen schuiven een
  titel op of halen hem eruit.

## 3. Trainen en de catalogus bijhouden

```mermaid
flowchart TB
    IMP["npm run import:catalog<br/>(backend)"] -- "boeken + originele rijen (sources)" --> MG[("MongoDB")]
    IMP -- "POST /api/admin/retrain" --> RT
    START["AI service start"] --> RT["training in de achtergrond"]
    MG -- "catalogus" --> RT
    DS[["xlsx: studenten en interacties<br/>(of opgeschoonde versie op de server)"]] --> RT
    RT --> CLEAN["cleaning<br/>(zelfde code als de notebooks)"]
    CLEAN --> FIT["fit: woordenschat, synoniemen, TF-IDF,<br/>item KNN, random forest"]
    FIT -- "nieuw model, in één keer gewisseld" --> SERVE["/api/recommendations"]
    FIT -- "synoniemen" --> MG
```

* **Eén catalogus.** Het model leest de catalogus uit dezelfde MongoDB als de app. Komt er een boek bij, dan kent het
  model het na de import meteen. Types, genres en talen leert het model uit de data, niet uit code.
* **Trainen zonder onderbreking.** Een training duurt een paar seconden. Het oude model blijft antwoorden tot het nieuwe
  klaar is; mislukt de training, dan blijft het oude in gebruik (`api/training.py`).
* **Dezelfde code overal.** De notebooks, de training en de API gebruiken hetzelfde package `reading_coach`. Wat ik in de
  notebooks onderbouw, is precies wat in productie draait.

## 4. Deployment

```mermaid
flowchart LR
    GH["GitHub<br/>3 repositories"] -- "push naar main:<br/>tests, build, deploy hook" --> R
    subgraph R["Render (Docker)"]
        W["frontend<br/>nginx"]
        A["backend<br/>Node"]
        M["AI service<br/>Python, model getraind tijdens de build"]
    end
    A --> N[("Neon<br/>PostgreSQL")]
    A --> AT[("MongoDB Atlas")]
    M --> AT
```

* Elke service heeft een eigen Dockerfile en een eigen CI/CD pipeline in GitHub Actions: eerst de tests, dan pas deployen.
* De dataset van de opdrachtgever staat niet op GitHub. Render krijgt hem als secret file; de build traint het model en
  verwijdert de ruwe dataset daarna weer uit de image.
* Geheimen (`AI_API_KEY`, connection strings, JWT secret) staan alleen in Render en in lokale `.env` bestanden.

## 5. Voorbeeld: van profiel naar verhaaltje

Een student met niveau 2F, interesses *vriendschap* en *sport*, die boeken wil lezen voor zijn plezier:

1. De backend stuurt `{"languageLevel": "2F", "materialTypes": ["boek"], "topics": ["vriendschap", "sport"], ...}` en de
   leeslijst.
2. Het model berekent voor elke titel 14 kenmerken (niveauverschil, past het type, past het genre, tekstovereenkomst met
   de interesses inclusief synoniemen, lijkt het op eerder gewaardeerd, past de leestijd, populariteit, collaborative
   score, ...).
3. Het random forest geeft per titel een kans dat de student hem goed vindt; te moeilijke titels vallen af; de
   variatiestap kiest 5 titels die niet te veel op elkaar lijken.
4. `explain.py` maakt van dezelfde kenmerken het verhaaltje: *"Het gaat over vriendschap, en daar lees jij graag over.
   Het is een boek op 2F, precies jouw niveau, en al is het langer dan je wilde, in ongeveer 4 keer heb je het uit."*
5. De backend plakt er eventueel de sterren van vergelijkbare leerlingen achter en de frontend toont het op de kaart.

## Bronnen

* [FastAPI documentatie: lifespan events en background work](https://fastapi.tiangolo.com/advanced/events/)
* [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457)
* [scikit-learn: RandomForestClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html)
* Carbonell en Goldstein (1998), *The use of MMR, diversity-based reranking for reordering documents and producing
  summaries*, SIGIR: de variatiestap.
