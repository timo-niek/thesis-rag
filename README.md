# Thesis RAG: Vraag-antwoordsysteem over mijn scriptie: Tense Information Logic

Een Retrieval-Augmented Generation (RAG) systeem waarmee je vragen kan stellen over mijn masterscriptie *"Tense Information Logic"* (Universiteit van Amsterdam, 2025). De sciptie is hier online te vinden: https://eprints.illc.uva.nl/id/eprint/2393/1/MoL-2025-22.text.pdf.

## TO DO:
1. De thesis bevat veel wiskundige bewijzen die opgeschreven zijn in wiskundige symbolen. Deze zijn moeilijk te interpreteren door de pdf reader. In plaats van een pdf te gebruiken zou het beter zijn om de latex code te gebruiken.
2. Het zou handig zijn als je per antwoord kan zien welk deel van de scriptie gebruikt is als context.


## Hoe het werkt

1. **Ingest** — De thesis-PDF wordt opgesplitst in chunks van ~500 karakters. Elk chunk wordt omgezet naar een vector embedding met OpenAI's `text-embedding-3-small` model en opgeslagen in een lokale ChromaDB vector database.
2. **Query** — Wanneer je een vraag stelt, zoekt het systeem de meest relevante chunks op via cosine similarity en geeft deze als context mee aan `gpt-4o-mini`, dat een antwoord genereert op basis van de thesis.

## Installatie

```bash
pip install -r requirements.txt
export OPENAI_API_KEY="jouw-key-hier"
```

Plaats de thesis-PDF in `data/thesis.pdf`.

## Gebruik

```bash
# Stap 1: Thesis inladen in de vector database
python ingest.py

# Stap 2: Vragen stellen
python query.py
```

## Voorbeeld
Vraag: Is Tense Information Logic decidable?
Antwoord: Yes. The thesis proves decidability of Tense Information Logic via a filtration argument, showing that every satisfiable formula can be satisfied in a finite model.