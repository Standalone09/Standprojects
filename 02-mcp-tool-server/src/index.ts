import {McpServer} from "@modelcontextprotocol/sdk/server/mcp.js";
import {StdioServerTransport} from "@modelcontextprotocol/sdk/server/stdio.js";
import {z} from "zod";
const server=new McpServer({name:"operations-tools",version:"1.0.0"});
const tasks=new Map<string,{title:string;status:string}>();let id=1;
server.tool("list_tasks","List tasks in the demo store",{},async()=>({content:[{type:"text",text:JSON.stringify([...tasks].map(([id,t])=>({id,...t})))}]}));
server.tool("create_task","Create a task",{title:z.string().min(3).max(120)},async({title})=>{const key=String(id++);tasks.set(key,{title,status:"open"});return{content:[{type:"text",text:JSON.stringify({id:key,title,status:"open"})}]};});
await server.connect(new StdioServerTransport());