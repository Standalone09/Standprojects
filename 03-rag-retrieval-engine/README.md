# RAG Retrieval Engine

A tiny retrieval service that ranks a fixed document collection with TF-IDF and returns source IDs and relevance scores. It demonstrates the retrieval stage of a RAG pipeline without pretending to generate a grounded answer.

**Stack:** Python, FastAPI, scikit-learn

## Run
```bash
python -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn scikit-learn
uvicorn app:app --reload
```
POST `/retrieve` with `{"query":"How are incidents recorded?","top_k":2}`.

## Production extensions
Replace the in-memory corpus with a document ingestion pipeline and vector store; add chunking, metadata filters, access-control trimming, evaluation sets and a generation layer that cites only retrieved evidence.
