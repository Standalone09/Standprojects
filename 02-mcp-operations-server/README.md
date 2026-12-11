# MCP Operations Server

A real Model Context Protocol server using the official TypeScript/JavaScript SDK. It exposes four validated tools and persists tasks to a local JSON file.

## Run
- Node.js 20+
- `npm install`
- `npm start` (starts an MCP stdio process; it waits for an MCP client)

## Tools
- `list_tasks`: optional owner/status filters.
- `create_task`: validates title, owner and priority.
- `update_task_status`: updates a task lifecycle state.
- `get_task`: fetches one task by ID.

## Connect
Configure your MCP host to launch `node /absolute/path/to/src/index.js` with the project directory as its working directory. The server communicates over stdio; do not run it behind a public HTTP endpoint without an explicit authenticated transport and authorization layer.

## Data and safety
Tasks are stored in `mcp-tasks.json`. Tool inputs are schema-validated and tool names are allow-listed. This demo has no user identity or tenant isolation; use a per-user database and authorization policy for shared deployments.
