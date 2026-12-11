from fastapi import FastAPI
from pydantic import BaseModel,Field
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
app=FastAPI(title="Source-grounded retrieval demo")
docs=[{"id":"hr-1","text":"Leave requests are submitted through the HR portal and approved by managers."},{"id":"ops-2","text":"Incidents record impact, timeline, owner and mitigation."},{"id":"eng-3","text":"Services expose health endpoints and structured logs."}]
vectorizer=TfidfVectorizer(stop_words="english"); matrix=vectorizer.fit_transform([d["text"] for d in docs])
class Question(BaseModel):
 query:str=Field(min_length=3,max_length=500)
 top_k:int=Field(default=2,ge=1,le=3)
@app.post("/retrieve")
def retrieve(q:Question):
 scores=cosine_similarity(vectorizer.transform([q.query]),matrix)[0]
 ranked=sorted(zip(scores,docs),key=lambda x:x[0],reverse=True)[:q.top_k]
 hits=[{"id":d["id"],"text":d["text"],"score":round(float(s),4)} for s,d in ranked if s>0]
 return {"context":"\n".join(x["text"] for x in hits),"sources":hits,"grounding_note":"Answer only from returned sources; say when evidence is insufficient."}