# Realtime Collaboration Hub

A minimal WebSocket room server supporting room joins, message broadcasts and disconnect cleanup.

**Stack:** Node.js, ws

## Run
```bash
npm init -y
npm install ws
node server.js
```
Connect to `ws://localhost:8080`, then send `{"type":"join","room":"demo"}`. Send `{"type":"message","text":"Hello room"}` to broadcast.

## Limitations
This is a single-process demo with no persistence or authentication. Add authenticated room membership, origin checks, message rate limits, payload validation, heartbeat handling and a shared pub/sub layer before horizontal scaling.
