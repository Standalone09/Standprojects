# Standprojects — 10 runnable engineering projects

A public portfolio of original, independently runnable applications covering full-stack workflows, AI-adjacent retrieval, MCP tool execution, .NET APIs, event delivery, authentication and observability.

These are portfolio builds, not claims of client deployments. Each folder contains its own application and run guide. The projects favor clear, inspectable implementations over empty scaffolds or inflated production-readiness claims.

## Projects

| # | Project | What works | Stack | Run |
|---|---|---|---|---|
| 01 | [Project Ops Assistant](./01-project-ops-assistant/) | Project/task dashboard, persistent task updates, deterministic workspace Q&A | Node.js, HTTP, browser JS | `node app.js` · :3001 |
| 02 | [MCP Operations Server](./02-mcp-operations-server/) | MCP stdio server with list/create/update/get task tools and validation | Node.js, MCP SDK, Zod | `npm install && npm start` |
| 03 | [Knowledge Base Search](./03-knowledge-base-search/) | Document ingestion, ranked retrieval, source IDs, persistent library | Node.js, browser JS | `node app.js` · :3003 |
| 04 | [Sprint Planner](./04-sprint-planner/) | Backlog CRUD, ownership, estimates, status workflow and sprint totals | Node.js, browser JS | `node app.js` · :3004 |
| 05 | [Live Team Room](./05-live-team-room/) | Multi-browser live updates via SSE, shared messages and tasks | Node.js, SSE | `node app.js` · :3005 |
| 06 | [.NET Work Items API](./06-dotnet-work-items-api/) | Validated CRUD, filtering, status transitions and file persistence | ASP.NET Core 8, C# | `dotnet run` |
| 07 | [Invoice Intelligence](./07-invoice-intelligence/) | Invoice text extraction, confidence signals, review queue and persistence | Python 3.11, stdlib | `python3 app.py` · :3007 |
| 08 | [Event Delivery Platform](./08-event-delivery-platform/) | Durable local queue, retry policy, dead-letter queue and replay | Node.js, browser JS | `node app.js` · :3008 |
| 09 | [Secure Workspace](./09-secure-workspace/) | scrypt password hashing, signed bearer tokens, RBAC and audit events | Node.js crypto, browser JS | `node app.js` · :3009 |
| 10 | [API Observability Console](./10-api-observability/) | Correlation IDs, request logs, latency/error metrics and dashboard | Node.js, browser JS | `node app.js` · :3010 |

## Quick start

Each app is isolated. Open its folder and follow its README. Most apps use only Node.js built-ins and require Node 20+; the MCP server installs the official SDK, the .NET API requires the .NET 8 SDK, and Invoice Intelligence uses Python 3.11+.

Example:

```bash
cd 01-project-ops-assistant
node app.js
# open http://localhost:3001
```

## Verification\n\nA GitHub Actions workflow runs Node syntax checks, installs and checks the MCP SDK server, exercises the HTTP applications through an end-to-end smoke-test script, compiles the Python app, and builds the .NET API. Run the HTTP checks locally with `node scripts/smoke-test.js` (Node.js 20+ and Python 3.11+). The workflow has been added; check the Actions tab for its latest run status.\n\n## What to inspect first

1. **Project Ops Assistant** — practical product workflow, API design, persistence and a grounded assistant experience.
2. **MCP Operations Server** — protocol-based tool discovery and validated execution.
3. **Knowledge Base Search** — ingestion, retrieval scoring and source attribution.
4. **Secure Workspace** — password hashing, token verification, role checks and audit trail.
5. **.NET Work Items API** — minimal API design, validation and state management.

## Engineering boundaries

- Apps with JSON persistence are intended for local, single-instance demos. They are not substitutes for a transactional database under concurrent production load.
- The knowledge assistant and knowledge-base search use deterministic local matching; they do not claim to be LLM agents or embedding-based vector search.
- Invoice Intelligence extracts fields from supplied OCR text; it does not perform OCR or parse PDF binaries.
- The Secure Workspace is a local security demonstration. Its default secret and self-service admin option must be changed/removed before deployment.
- The event platform simulates queue semantics locally; it is not a Kafka/RabbitMQ replacement.
- See each project README for its limitations and production evolution path.

## Repository standards

No credentials or real customer data belong here. Use sample data only. Contributions should include reproducible run steps and a test or smoke-test procedure.

Maintained at [github.com/Standalone09](https://github.com/Standalone09).
