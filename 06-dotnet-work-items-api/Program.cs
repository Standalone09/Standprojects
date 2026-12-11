using System.Collections.Concurrent;
var builder=WebApplication.CreateBuilder(args);var app=builder.Build();
var items=new ConcurrentDictionary<int,WorkItem>();var next=0;
app.MapGet("/health",()=>Results.Ok(new{status="ok"}));
app.MapGet("/api/work-items",()=>Results.Ok(items.Values.OrderBy(x=>x.Id)));
app.MapPost("/api/work-items",(CreateWorkItem input)=>{if(string.IsNullOrWhiteSpace(input.Title)||input.Title.Length>160)return Results.BadRequest(new{error="Title required (max 160 chars)"});var item=new WorkItem(Interlocked.Increment(ref next),input.Title.Trim(),false);items[item.Id]=item;return Results.Created($"/api/work-items/{item.Id}",item);});
app.MapPost("/api/work-items/{id:int}/complete",(int id)=>{if(!items.TryGetValue(id,out var item))return Results.NotFound();var done=item with{Completed=true};items[id]=done;return Results.Ok(done);});
app.Run();record CreateWorkItem(string Title);record WorkItem(int Id,string Title,bool Completed);