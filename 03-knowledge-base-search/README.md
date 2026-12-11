# Knowledge Base Search

A self-contained knowledge base with document ingestion, ranked keyword retrieval, source IDs, persistence and a responsive browser UI.

## Run
`node app.js` then open http://localhost:3003 (Node.js 20+; no npm packages).

## Features
- Seeded handbook, release and onboarding documents.
- Add documents with tags; stored in `documents.json`.
- Search ranks matching documents and returns source IDs plus relevance scores.
- JSON API: `GET /api/documents`, `POST /api/documents`, `POST /api/search`.

## Retrieval approach
This is a deterministic lexical baseline with stop-word filtering and term-frequency scoring. It is not represented as vector search or semantic embeddings. A production evolution would add chunking, embedding generation, a vector index, access-control filters and evaluation sets.
