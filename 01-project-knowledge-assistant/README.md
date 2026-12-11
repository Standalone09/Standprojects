# Project Knowledge Assistant

A small project Q&A API that searches structured project records and returns owners, status, due dates and resource references.

**Stack:** TypeScript, Express, Zod

## Run
```bash
npm init -y
npm install express zod
npm install -D typescript tsx @types/express @types/node
npx tsx src/index.ts
```
POST `/ask` with `{"query":"Atlas"}`. GET `/health` for a health check.

## Design notes
The demo uses a small in-memory dataset and transparent keyword matching. A production version should add persistent storage, access control, tenant filtering, observability and a retrieval/evaluation layer. Do not expose project records without authorization.
