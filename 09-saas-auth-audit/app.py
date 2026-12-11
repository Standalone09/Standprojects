import os,time
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
from passlib.context import CryptContext
from jose import jwt
secret=os.environ.get("JWT_SECRET")
if not secret: raise RuntimeError("Set JWT_SECRET to a long random value")
pwd=CryptContext(schemes=["bcrypt"],deprecated="auto");app=FastAPI()
users={};audit=[]
class Credentials(BaseModel):
 username:str=Field(min_length=3,max_length=80)
 password:str=Field(min_length=12,max_length=128)
@app.post("/register")
def register(c:Credentials):
 if c.username in users:raise HTTPException(409,"User exists")
 users[c.username]=pwd.hash(c.password);audit.append({"event":"registered","user":c.username,"at":int(time.time())});return {"created":True}
@app.post("/login")
def login(c:Credentials):
 if c.username not in users or not pwd.verify(c.password,users[c.username]):raise HTTPException(401,"Invalid credentials")
 token=jwt.encode({"sub":c.username,"exp":int(time.time())+900},secret,algorithm="HS256")
 audit.append({"event":"login","user":c.username,"at":int(time.time())});return {"access_token":token,"token_type":"bearer"}
@app.get("/audit")
def events():return {"events":audit}