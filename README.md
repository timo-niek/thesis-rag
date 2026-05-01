# Thesis RAG: Question-Answering System for my Thesis: Tense Information Logic

A Retrieval-Augmented Generation (RAG) system for asking questions about my master's thesis *"Tense Information Logic"* (University of Amsterdam, 2025). The thesis is available online at: https://eprints.illc.uva.nl/id/eprint/2393/1/MoL-2025-22.text.pdf.

## TO DO:
1. The thesis contains many mathematical proofs written in formal symbols, which are difficult to parse from a PDF. Using the LaTeX source instead would improve accuracy.
2. It would be useful to show which part of the thesis was used as context for each answer.

## How it works

1. **Ingest** — The thesis PDF is split into chunks of ~500 characters. Each chunk is converted into a vector embedding using OpenAI's `text-embedding-3-small` model and stored in a local ChromaDB vector database.
2. **Query** — When you ask a question, the system retrieves the most relevant chunks via cosine similarity and passes them as context to `gpt-4o-mini`, which generates an answer based on the thesis.

## Installation

```bash
pip install -r requirements.txt
export OPENAI_API_KEY="your-key-here"
```

Place the thesis PDF at `data/thesis.pdf`.

## Usage

```bash
# Step 1: Load the thesis into the vector database
python ingest.py

# Step 2: Ask questions
python query.py
```

## Example
Question: Is Tense Information Logic decidable?
Answer: Yes. The thesis proves decidability of Tense Information Logic via a filtration argument, showing that every satisfiable formula can be satisfied in a finite model.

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