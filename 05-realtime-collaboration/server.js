const {WebSocketServer,WebSocket}=require("ws");
const wss=new WebSocketServer({port:8080}),rooms=new Map();
function send(ws,data){if(ws.readyState===WebSocket.OPEN)ws.send(JSON.stringify(data));}
wss.on("connection",ws=>{ws.on("message",raw=>{let m;try{m=JSON.parse(raw.toString())}catch{return send(ws,{type:"error",message:"Invalid JSON"})}
if(m.type==="join"&&typeof m.room==="string"&&m.room.length<=80){ws.room=m.room;if(!rooms.has(m.room))rooms.set(m.room,new Set());rooms.get(m.room).add(ws);return send(ws,{type:"joined",room:m.room});}
if(m.type==="message"&&ws.room&&typeof m.text==="string"&&m.text.length<=2000)for(const peer of rooms.get(ws.room)||[])send(peer,{type:"message",text:m.text});});
ws.on("close",()=>{if(!ws.room)return;const peers=rooms.get(ws.room);peers?.delete(ws);if(peers?.size===0)rooms.delete(ws.room);});});
console.log("WebSocket server on :8080");