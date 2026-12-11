import {randomUUID} from "node:crypto";
type Event={id:string;type:string;payload:unknown;attempts:number};
type Handler=(event:Event)=>Promise<void>;
const handlers=new Map<string,Handler[]>(),deadLetters:Event[]=[];
function subscribe(type:string,handler:Handler){handlers.set(type,[...(handlers.get(type)??[]),handler]);}
async function publish(event:Event){for(const handler of handlers.get(event.type)??[]){let delivered=false;for(let attempt=1;attempt<=3&&!delivered;attempt++){try{await handler({...event,attempts:attempt});delivered=true;}catch{if(attempt===3)deadLetters.push({...event,attempts:attempt});else await new Promise(r=>setTimeout(r,100*2**(attempt-1)));}}}}
subscribe("task.completed",async e=>console.log("Notify:",e.payload));
publish({id:randomUUID(),type:"task.completed",payload:{taskId:"T-42"},attempts:0}).then(()=>console.log("Dead letters:",deadLetters.length));