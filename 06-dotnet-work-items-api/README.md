# .NET Work Items API

A minimal REST API to create, list and complete work items, implemented with ASP.NET Core minimal APIs.

**Stack:** C#, .NET 8+

## Run
```bash
dotnet new web --name WorkItemsApi
# Replace the generated Program.cs with this folder's Program.cs
cd WorkItemsApi
dotnet run
```
Endpoints: `GET /health`, `GET /api/work-items`, `POST /api/work-items`, and `POST /api/work-items/{id}/complete`.

## Limitations
The store is in-memory. Add EF Core persistence, authentication/authorization, OpenAPI, integration tests, pagination and structured logging for a production service.
