import re
from decimal import Decimal,InvalidOperation
PATTERNS={"invoice_number":r"(?im)^\s*invoice\s*(?:no|number|#)\s*[:#-]?\s*([A-Z0-9-]+)","date":r"(?im)^\s*date\s*[:#-]?\s*(\d{4}-\d{2}-\d{2})","total":r"(?im)^\s*total\s*[:#-]?\s*([0-9,]+(?:\.\d{2})?)"}
def extract(text:str)->dict:
 out={}
 for key,pattern in PATTERNS.items():
  m=re.search(pattern,text);value=m.group(1).replace(",","") if m else None
  if key=="total" and value:
   try:value=str(Decimal(value).quantize(Decimal("0.01")))
   except InvalidOperation:value=None
  out[key]={"value":value,"found":value is not None}
 out["needs_human_review"]=not all(v["found"] for v in out.values())
 return out
if __name__=="__main__":print(extract("Invoice No: INV-42\nDate: 2026-04-12\nTotal: 12,450.00"))