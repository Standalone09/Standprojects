# Sprint Planner

A working sprint board with a three-column workflow, story-point estimates, ownership, priority, CRUD APIs and JSON persistence.

## Run
`node app.js` (Node.js 20+) → http://localhost:3004

## Features
- Create work items with owner, points and priority.
- Move items between Todo, In progress and Done.
- Delete items and see live sprint totals.
- Data persists in `board.json`.
- API: `GET /api/board`, `POST /api/items`, `PATCH /api/items/:id`, `DELETE /api/items/:id`.

## Engineering decisions
Input validation protects story points and status transitions. For a multi-team product, move persistence to PostgreSQL, add optimistic concurrency and enforce project membership on every write.
