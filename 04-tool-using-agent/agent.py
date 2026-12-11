"""Allow-listed tool execution example; replace demo functions with authenticated adapters."""
from dataclasses import dataclass
from typing import Callable,Any
@dataclass
class Tool:
 description:str
 run:Callable[...,Any]
def add(a:float,b:float)->float:return a+b
def ticket(ticket_id:str)->dict:return {"ticket_id":ticket_id,"status":"open"}
TOOLS={"add":Tool("Add two numbers",add),"ticket_lookup":Tool("Look up demo ticket",ticket)}
def execute(name:str,args:dict)->dict:
 if name not in TOOLS: raise ValueError("Tool is not allow-listed")
 if not isinstance(args,dict): raise TypeError("Arguments must be an object")
 return {"tool":name,"arguments":args,"result":TOOLS[name].run(**args)}
if __name__=="__main__": print(execute("add",{"a":19,"b":23}))