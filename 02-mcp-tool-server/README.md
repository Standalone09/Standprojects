# MCP Operations Tool Server

An MCP server exposing two tools: `list_tasks` and `create_task`. It demonstrates how an MCP client discovers tools and submits validated arguments to a server-side handler.

**Stack:** TypeScript, Model Context Protocol SDK, Zod

## Run
```bash
npm init -y
npm install @modelcontextprotocol/sdk zod
npm install -D tsx typescript
npx tsx src/index.ts
```
The server uses stdio transport. Configure it in an MCP-compatible client using the absolute command path and arguments.

## Limitations
Tasks are held in memory and disappear when the process exits. Add identity, authorization, durable storage, audit logging and per-tool rate limits before real use.
