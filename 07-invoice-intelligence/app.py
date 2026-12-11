"""Invoice intelligence demo: upload text/CSV invoice content, extract fields and review confidence. Python 3.11+, stdlib only."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
import json, re, uuid, os
from datetime import datetime, timezone
PORT=int(os.getenv("PORT","3007")); STORE=os.path.join(os.path.dirname(__file__),"invoices.json")
def load():
    try:
        with open(STORE,encoding="utf-8") as f:return json.load(f)
    except (OSError,json.JSONDecodeError):return []
records=load()
def extract(text):
    patterns={"invoice_number":r"(?:invoice\s*(?:no|number|#)?)\s*[:#-]?\s*([A-Z0-9-]+)","invoice_date":r"(?:invoice\s*date|date)\s*[:#-]?\s*(\d{1,4}[/-]\d{1,2}[/-]\d{1,4})","vendor":r"(?:vendor|supplier|from)\s*[:#-]?\s*([^\n,]+)","currency_amount":r"(?:grand\s*total|total\s*due|total)\s*[:#-]?\s*([A-Z]{0,3}\s?[$₹€£]?\s?[\d,]+\.\d{2})","tax_id":r"(?:gstin|tax\s*id)\s*[:#-]?\s*([A-Z0-9]{8,20})"}
    fields={};confidence={}
    for key,pattern in patterns.items():
        m=re.search(pattern,text,re.I)
        fields[key]=m.group(1).strip() if m else None
        confidence[key]=0.95 if m and key in ("invoice_number","currency_amount") else (0.8 if m else 0.0)
    return {"fields":fields,"confidence":confidence,"needs_review":any(v is None for v in fields.values())}
def save():
    tmp=STORE+".tmp"
    with open(tmp,"w",encoding="utf-8") as f:json.dump(records,f,indent=2)
    os.replace(tmp,STORE)
HTML="""<!doctype html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width'><title>Invoice Intelligence</title><style>body{font:15px system-ui;background:#f3f6f9;color:#172033;margin:0}header{background:#203b58;color:white;padding:22px 6%}main{max-width:900px;margin:25px auto;padding:0 16px}.card{background:white;padding:18px;border:1px solid #e2e8f0;border-radius:12px;margin:15px 0}textarea{width:100%;box-sizing:border-box;min-height:180px;padding:12px;font:14px monospace;border:1px solid #cbd5e1;border-radius:8px}button{padding:10px 15px;background:#2563a6;color:white;border:0;border-radius:8px;cursor:pointer}.field{padding:9px;border-bottom:1px solid #edf0f4}.muted{color:#667085}</style></head><body><header><h1>Invoice Intelligence</h1><div>Extract invoice fields and route incomplete records for human review.</div></header><main><section class='card'><h2>Paste invoice text</h2><p class='muted'>Works with OCR text copied from a PDF or scanned document.</p><form id='f'><textarea name='text' placeholder='Invoice No: INV-2026-0042&#10;Vendor: Northwind Supplies&#10;Invoice Date: 2026-12-01&#10;GSTIN: 22AAAAA0000A1Z5&#10;Grand Total: INR 12,450.00' required></textarea><p><button>Extract and save</button></p></form><div id='result'></div></section><section class='card'><h2>Processed invoices</h2><div id='list'></div></section></main><script>
const esc=s=>String(s??'—').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
async function refresh(){let d=await fetch('/api/invoices').then(r=>r.json());document.querySelector('#list').innerHTML=d.map(x=>'<div class="field"><b>'+esc(x.fields.invoice_number)+'</b> · '+esc(x.fields.vendor)+' · '+esc(x.fields.currency_amount)+' '+(x.needs_review?' <b>Needs review</b>':'')+'</div>').join('')}
document.querySelector('#f').onsubmit=async e=>{e.preventDefault();let text=new FormData(e.target).get('text');let r=await fetch('/api/extract',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({text})});let x=await r.json();document.querySelector('#result').innerHTML='<h3>Extraction result</h3>'+Object.entries(x.fields).map(([k,v])=>'<div class="field">'+k+': <b>'+esc(v)+'</b> <span class="muted">confidence '+x.confidence[k]+'</span></div>').join('')+(x.needs_review?'<p><b>Human review required:</b> one or more fields are missing.</p>':'<p>All configured fields extracted.</p>');refresh()};refresh();
</script></body></html>"""
class Handler(BaseHTTPRequestHandler):
    def send_json(self,status,obj):
        data=json.dumps(obj).encode();self.send_response(status);self.send_header("content-type","application/json");self.send_header("content-length",str(len(data)));self.end_headers();self.wfile.write(data)
    def do_GET(self):
        if urlparse(self.path).path=="/":
            data=HTML.encode();self.send_response(200);self.send_header("content-type","text/html; charset=utf-8");self.send_header("content-length",str(len(data)));self.end_headers();self.wfile.write(data)
        elif self.path=="/api/invoices":self.send_json(200,records)
        elif self.path=="/health":self.send_json(200,{"ok":True,"count":len(records)})
        else:self.send_json(404,{"error":"Not found"})
    def do_POST(self):
        if self.path!="/api/extract":return self.send_json(404,{"error":"Not found"})
        try:
            n=int(self.headers.get("content-length","0"))
            if n>1_000_000:return self.send_json(413,{"error":"Payload too large"})
            body=json.loads(self.rfile.read(n) or b"{}");text=body.get("text","")
            if not isinstance(text,str) or not text.strip():return self.send_json(400,{"error":"text is required"})
            result=extract(text);result.update({"id":str(uuid.uuid4()),"created_at":datetime.now(timezone.utc).isoformat()})
            records.append(result);save();self.send_json(201,result)
        except (ValueError,json.JSONDecodeError):self.send_json(400,{"error":"Invalid JSON"})
    def log_message(self,*args):pass
if __name__=="__main__":
    print(f"Invoice Intelligence running at http://localhost:{PORT}")
    HTTPServer(("127.0.0.1",PORT),Handler).serve_forever()
