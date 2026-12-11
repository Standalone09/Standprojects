# Live Team Room

A working multi-client team room using Server-Sent Events (SSE), persistent shared messages and a small shared task list.

## Run
`node app.js` → http://localhost:3005 (Node.js 20+, no dependencies). Open the page in two browser windows and send a message to see live updates.

## Features
- Browser EventSource connection receives live change notifications.
- Shared messages with user and timestamp.
- Shared tasks with completion toggles.
- JSON persistence in `room.json`.
- API: `GET /api/state`, `GET /events`, `POST /api/messages`, `POST /api/tasks`, `PATCH /api/tasks/:id`.

## Notes
SSE is intentionally used for server-to-browser updates; writes use HTTP. The demo has no identity layer or per-room access control. Add authentication, room membership and a broker (Redis/NATS) before exposing it to untrusted networks.
