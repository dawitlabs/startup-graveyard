import json,sys
from pathlib import Path
from unstructured.partition.auto import partition
p=Path(sys.argv[1]).resolve(strict=True)
if p.suffix.lower() not in {".txt",".html",".docx",".pdf"} or p.stat().st_size>25*1024*1024: raise ValueError("Unsupported document")
print(json.dumps({"status":"pending-editorial-review","elements":[{"text":str(e),"type":e.category} for e in partition(filename=str(p))]}))
