# Work Items API (.NET 8)

A runnable ASP.NET Core Minimal API with validated CRUD operations, status transitions, filtering, CORS and atomic JSON-file persistence.

## Run
- Install .NET 8 SDK.
- `dotnet run --urls http://localhost:5080`
- Health: http://localhost:5080/health

## Endpoints
- `GET /api/work-items?status=open`
- `POST /api/work-items` JSON: `{"title":"Prepare release","owner":"Kundan","priority":"high"}`
- `GET /api/work-items/{guid}`
- `PATCH /api/work-items/{guid}/status` JSON: `{"status":"done"}`
- `DELETE /api/work-items/{guid}`

## Design
Uses immutable records, validation, a concurrent in-memory index and atomic file replacement for persistence. This is a single-instance sample; production deployment should use a relational database, EF Core migrations, authentication/authorization, structured logging, rate limiting and integration tests.
