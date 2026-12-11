# Project Ops Assistant

A runnable project workspace with a browser dashboard, persistent JSON storage, task lifecycle management and grounded Q&A over project metadata.

## Run
- Node.js 20+
- `node app.js`
- Open http://localhost:3001

Data is created in `data.json` on first run. Keep this file private if you add real company information.

## Workflows
- View two seeded projects, owners, deadlines, resources and tasks.
- Add tasks with an assignee and project.
- Advance task status through Todo → In progress → Blocked → Done.
- Ask the workspace questions about owners, schedules, tasks and resources.
- Use `GET /api/overview`, `POST /api/tasks`, `PATCH /api/tasks/:id`, `POST /api/ask`.

## Design notes
The assistant is intentionally transparent: it performs deterministic keyword matching over local project records and does not pretend to be an LLM or invent answers. Replace the JSON repository with PostgreSQL and add tenant-level authorization before multi-user deployment.

## API smoke test
```bash
curl http://localhost:3001/api/overview
curl -X POST http://localhost:3001/api/tasks -H 'content-type: application/json' -d '{"title":"Review release","assignee":"Kundan","projectId":"p1"}'
curl -X POST http://localhost:3001/api/ask -H 'content-type: application/json' -d '{"question":"Who owns payments?"}'
```
