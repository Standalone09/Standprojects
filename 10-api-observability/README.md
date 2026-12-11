# API Observability Starter

An Express service that assigns a request correlation ID and logs structured request metadata and response latency.

**Stack:** Node.js, Express

## Run
```bash
npm init -y
npm install express
node server.js
```
Try `GET /health` and `GET /api/example`; inspect the JSON log line and `x-request-id` response header.

## Next steps
Add metrics, distributed tracing, log redaction, sampling, alerting and service-level objectives. Avoid logging secrets or personal data.
