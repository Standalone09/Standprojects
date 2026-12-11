# Event Delivery Platform

A runnable event-delivery simulator with durable local queue state, bounded retries, delayed retry eligibility, dead-letter inspection and replay.

## Run
`node app.js` → http://localhost:3008 (Node.js 20+, no dependencies).

## Try it
- Publish a normal event, then click Process ready events to deliver it.
- Publish with “Simulate downstream failure”; process it three times to move it to the dead-letter queue.
- Replay a dead letter and process it again.
- Queue, delivered and dead-letter records persist in `events.json`.

## API
- `POST /api/events`
- `POST /api/process`
- `POST /api/replay/:id`
- `GET /api/state`

## Architecture notes
This is a single-process durable simulator, not Kafka or RabbitMQ. The event envelope includes ID, type, payload, status, attempt count and timestamps. Production work would add an external broker, idempotency keys, exponential backoff with jitter, consumer groups, transactional outbox and distributed tracing.
