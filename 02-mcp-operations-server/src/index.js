// MCP server with validated, persistent work-item tools. Run as an MCP stdio process.
import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { CallToolRequestSchema, ListToolsRequestSchema } from '@modelcontextprotocol/sdk/types.js';
import { z } from 'zod';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const DB=path.join(process.cwd(),'mcp-tasks.json');
const initial=[{id:'demo-1',title:'Review release checklist',owner:'Mira',status:'open',priority:'high'}];
function read(){try{return JSON.parse(fs.readFileSync(DB,'utf8'))}catch{fs.writeFileSync(DB,JSON.stringify(initial,null,2));return structuredClone(initial)}}
let tasks=read();function persist(){fs.writeFileSync(DB,JSON.stringify(tasks,null,2))}
const tools=[
{name:'list_tasks',description:'List work items. Optionally filter by owner or status.',inputSchema:{owner:z.string().optional(),status:z.enum(['open','in_progress','done']).optional()}},
{name:'create_task',description:'Create a work item with a title, owner and priority.',inputSchema:{title:z.string().min(3).max(160),owner:z.string().min(1).max(80),priority:z.enum(['low','medium','high']).default('medium')}},
{name:'update_task_status',description:'Move a task to open, in_progress or done.',inputSchema:{id:z.string(),status:z.enum(['open','in_progress','done'])}},
{name:'get_task',description:'Fetch one task by ID.',inputSchema:{id:z.string()}}
];
const server=new Server({name:'standprojects-operations',version:'1.0.0'},{capabilities:{tools:{}}});
server.setRequestHandler(ListToolsRequestSchema,async()=>({tools:tools.map(t=>({name:t.name,description:t.description,inputSchema:{type:'object',properties:Object.fromEntries(Object.entries(t.inputSchema.shape).map(([k,v])=>[k,{type:'string'}])),additionalProperties:false}}))}));
server.setRequestHandler(CallToolRequestSchema,async request=>{
 const def=tools.find(t=>t.name===request.params.name);if(!def)return{content:[{type:'text',text:'Unknown tool'}],isError:true};
 const parsed=def.inputSchema.safeParse(request.params.arguments||{});if(!parsed.success)return{content:[{type:'text',text:parsed.error.message}],isError:true};
 const a=parsed.data;let result;
 switch(def.name){
 case'list_tasks':result=tasks.filter(t=>(!a.owner||t.owner.toLowerCase()===a.owner.toLowerCase())&&(!a.status||t.status===a.status));break;
 case'create_task':result={id:crypto.randomUUID(),title:a.title,owner:a.owner,priority:a.priority,status:'open',createdAt:new Date().toISOString()};tasks.push(result);persist();break;
 case'update_task_status':{const t=tasks.find(x=>x.id===a.id);if(!t)return{content:[{type:'text',text:'Task not found'}],isError:true};t.status=a.status;t.updatedAt=new Date().toISOString();persist();result=t;break}
 case'get_task':result=tasks.find(x=>x.id===a.id)||null;break;
 }
 return{content:[{type:'text',text:JSON.stringify(result,null,2)}]};
});
await server.connect(new StdioServerTransport());
