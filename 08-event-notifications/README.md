# Event-Driven Notification Pipeline

A small typed event bus showing event subscriptions, isolated handler execution, bounded retries with exponential backoff and a dead-letter collection.

**Stack:** TypeScript, Node.js

## Run
```bash
npm init -y
npm install -D typescript tsx @types/node
npx tsx src/index.ts
```

## Limitations
This is an in-process demonstration: events are not durable and delivery is not guaranteed across restarts. A production system should use a durable broker, idempotent consumers, retry topics, dead-letter monitoring and tracing.
