import json
from pathlib import Path

from occular import ocr_detailed

lines = ocr_detailed("invoice.png", tables=True, deskew=False, num_threads=2)
data = {"results": list(lines), "tables": lines.tables}
Path("invoice.json").write_text(
    json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
)
