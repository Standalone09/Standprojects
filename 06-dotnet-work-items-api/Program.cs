using System.Collections.Concurrent;
using System.ComponentModel.DataAnnotations;
using System.Text.Json;
var builder=WebApplication.CreateBuilder(args);
builder.Services.AddEndpointsApiExplorer();
builder.Services.AddCors(o=>o.AddDefaultPolicy(p=>p.WithOrigins("http://localhost:5173","http://localhost:3000").AllowAnyHeader().AllowAnyMethod()));
var app=builder.Build();app.UseCors();
var file=Path.Combine(app.Environment.ContentRootPath,"work-items.json");
var items=new ConcurrentDictionary<Guid,WorkItem>();
if(File.Exists(file)){try{foreach(var x in JsonSerializer.Deserialize<List<WorkItem>>(File.ReadAllText(file))??[])items[x.Id]=x;}catch{Console.Error.WriteLine("Could not read work-items.json; starting empty.");}}
void Save(){var tmp=file+".tmp";File.WriteAllText(tmp,JsonSerializer.Serialize(items.Values.OrderBy(x=>x.CreatedAt),new JsonSerializerOptions{WriteIndented=true}));File.Move(tmp,file,true);}
app.MapGet("/health",()=>Results.Ok(new{status="ok",count=items.Count}));
app.MapGet("/api/work-items",(string? status)=>Results.Ok(items.Values.Where(x=>status==null||x.Status.Equals(status,StringComparison.OrdinalIgnoreCase)).OrderBy(x=>x.CreatedAt)));
app.MapPost("/api/work-items",(CreateWorkItem input)=>{var errors=Validate(input);if(errors.Count>0)return Results.ValidationProblem(errors);var item=new WorkItem(Guid.NewGuid(),input.Title.Trim(),input.Owner.Trim(),input.Priority,"open",DateTimeOffset.UtcNow,null);items[item.Id]=item;Save();return Results.Created($"/api/work-items/{item.Id}",item);});
app.MapGet("/api/work-items/{id:guid}",(Guid id)=>items.TryGetValue(id,out var x)?Results.Ok(x):Results.NotFound());
app.MapPatch("/api/work-items/{id:guid}/status",(Guid id,UpdateStatus input)=>{if(!new[]{"open","in_progress","done"}.Contains(input.Status))return Results.BadRequest(new{error="status must be open, in_progress or done"});if(!items.TryGetValue(id,out var x))return Results.NotFound();var updated=x with{Status=input.Status,UpdatedAt=DateTimeOffset.UtcNow};items[id]=updated;Save();return Results.Ok(updated);});
app.MapDelete("/api/work-items/{id:guid}",(Guid id)=>{if(!items.TryRemove(id,out _))return Results.NotFound();Save();return Results.NoContent();});
app.Run();
static Dictionary<string,string[]> Validate(CreateWorkItem x){var e=new Dictionary<string,string[]>();if(string.IsNullOrWhiteSpace(x.Title)||x.Title.Length>160)e["title"]=["Title is required and must be at most 160 characters."];if(string.IsNullOrWhiteSpace(x.Owner)||x.Owner.Length>80)e["owner"]=["Owner is required and must be at most 80 characters."];if(!new[]{"low","medium","high"}.Contains(x.Priority))e["priority"]=["Priority must be low, medium or high."];return e;}
record WorkItem(Guid Id,string Title,string Owner,string Priority,string Status,DateTimeOffset CreatedAt,DateTimeOffset? UpdatedAt);
record CreateWorkItem(string Title,string Owner,string Priority="medium");
record UpdateStatus(string Status);
