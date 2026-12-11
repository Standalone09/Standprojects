# API Observability Console

A runnable Node.js observability demo with request correlation IDs, structured request logs, error-rate and latency metrics, a live browser dashboard and persistent log storage.

## Run
`node app.js` → http://localhost:3010 (Node.js 20+, no dependencies).

## Try it
- Generate successful, failed and slow requests from the dashboard.
- Inspect request IDs in response headers and log rows.
- Filter logs by path or HTTP status.
- Observe total requests, error rate and average latency.
- Logs persist in `request-log.json` (last 1,000 requests).

## API
- `GET /api/demo`
- `GET /api/fail`
- `GET /api/slow`
- `GET /api/metrics`

## Design notes
The middleware-style wrapper records method, path, status, duration, timestamp and correlation ID. Production systems should use a centralized telemetry backend, histograms/percentiles, OpenTelemetry traces, structured redaction, retention policies and alert thresholds.
