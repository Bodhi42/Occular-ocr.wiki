import os
from pathlib import Path

root = Path(__file__).resolve().parent / "occular-models"
os.environ["HF_HUB_CACHE"] = str(root / "hub")
os.environ["OCCULAR_LM_DIR"] = str(root / "lm-ru")
os.environ["HF_HUB_OFFLINE"] = "1"

from occular import ocr, reading_order_ready

print("reading_order_ready:", reading_order_ready())
path = root.parent / "receipt-header-pao.png"
text = ocr(str(path), num_threads=2)
print(text)
if "ИНН 5260998741" not in text:
    raise SystemExit("Проверьте результат распознавания чека")
