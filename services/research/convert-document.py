import sys,json
from pathlib import Path
from docling.document_converter import DocumentConverter
p=Path(sys.argv[1]).resolve(strict=True)
if not p.is_file() or p.suffix.lower() not in {".pdf",".docx"} or p.stat().st_size>25*1024*1024: raise ValueError("Unsupported local document")
result=DocumentConverter().convert(str(p))
print(json.dumps({"markdown":result.document.export_to_markdown(),"status":"pending-editorial-review"}))
