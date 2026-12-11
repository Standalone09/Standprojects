# Tool-Using Agent — Safe Execution Core

A provider-independent core for executing model-selected tools. The registry is allow-listed, arguments are passed as structured objects, and unknown tool names are rejected.

**Stack:** Python 3.10+

## Run
```bash
python agent.py
```

## Why this matters
An LLM should propose a tool call; application code must validate the tool name, validate its arguments, enforce the user's permissions, execute the operation and return a bounded result. Never pass model-generated text to a shell or eval.

## Next steps
Add JSON Schema/Pydantic argument models, identity-aware authorization, timeouts, idempotency keys, audit records and a model-provider adapter.
