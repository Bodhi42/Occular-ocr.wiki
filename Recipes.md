# Practical recipes

These examples use the published 0.5.1 API. Replace sample filenames with your documents. The image examples intentionally preserve both line records and table structure when tables are enabled.

## Export image OCR to JSON

```python
import json
from pathlib import Path
from occular import OCRPipeline, Settings

pipeline = OCRPipeline(Settings(tables=True))
lines = pipeline.process_image("invoice.png")
payload = {"results": list(lines), "tables": getattr(lines, "tables", [])}
Path("invoice.json").write_text(
    json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
)
```

## Export a PDF with explicit page metadata

```python
import json
from pathlib import Path
from occular import OCRPipeline

def main():
    pipeline = OCRPipeline()
    pages = pipeline.process_pdf("document.pdf", dpi=300, workers=2)
    payload = {"occular_version": "0.5.1", "render_dpi": 300, "pages": pages}
    Path("document.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
    )

if __name__ == "__main__":
    main()
```

Keep each page's `method`: `text` geometry is in PDF points, while `ocr` geometry is in processed-image pixels. The wrapper records render DPI; it does not transform coordinates or make OCR geometry directly suitable for an original-PDF overlay.

## Export each recognized table to CSV

```python
import csv
from pathlib import Path
from occular import OCRPipeline, Settings

pipeline = OCRPipeline(Settings(tables=True))
lines = pipeline.process_image("invoice.png")
out_dir = Path("tables")
out_dir.mkdir(exist_ok=True)

for index, table in enumerate(getattr(lines, "tables", []), start=1):
    grid = [[""] * table["n_cols"] for _ in range(table["n_rows"])]
    for cell in table["cells"]:
        grid[cell["r"]][cell["c"]] = cell.get("text", "")
    with (out_dir / f"table-{index}.csv").open(
        "w", newline="", encoding="utf-8-sig"
    ) as stream:
        csv.writer(stream).writerows(grid)
```

CSV does not encode merged cells: this example stores their text at the anchor position and leaves covered positions empty. Keep the JSON alongside it if you need spans. Values remain strings, not validated numbers or spreadsheet formulas.

## Render PDF pages as images for orientation/dewarp

The PDF OCR path in 0.5.1 does not run these preprocessing stages. This example uses the published PyMuPDF dependency to render each page, then uses the image path explicitly:

```python
import json
import tempfile
from pathlib import Path
try:
    import pymupdf
except ImportError:
    import fitz as pymupdf  # PyMuPDF before 1.24.3
from occular import OCRPipeline, Settings

pipeline = OCRPipeline(Settings(orientation=True, unwarp=True))
pages = []
dpi = 300

with pymupdf.open("photographed-pages.pdf") as doc:
    with tempfile.TemporaryDirectory() as temp:
        for number, page in enumerate(doc, start=1):
            image_path = Path(temp) / f"page-{number}.png"
            page.get_pixmap(dpi=dpi, colorspace=pymupdf.csRGB, alpha=False).save(
                str(image_path)
            )
            lines = pipeline.process_image(str(image_path))
            pages.append({
                "page": number,
                "method": "ocr",
                "coordinate_space": "processed_image_pixels",
                "render_dpi": dpi,
                "results": list(lines),
                "tables": getattr(lines, "tables", []),
            })

Path("processed-pages.json").write_text(
    json.dumps(pages, ensure_ascii=False, indent=2), encoding="utf-8"
)
```

This recognizes every rendered page, including pages with existing text. Boxes belong to the processed images; rotation/dewarp transforms are not mapped back to the original PDF. It creates JSON, not a searchable PDF.

## Draw direct layout regions

```python
from PIL import Image, ImageDraw
from occular import LayoutDetector

image = Image.open("page.png").convert("RGB")
layout = LayoutDetector().detect(image)
draw = ImageDraw.Draw(image)
for region in layout.regions:
    draw.rectangle(region.bbox, outline="red", width=3)
    draw.text(region.bbox[:2], f"{region.label} {region.score:.2f}", fill="red")
image.save("layout-preview.png")
```

The detector and overlay receive the same PIL image, so their pixel coordinate frames agree. These are region labels, not recognized line text or a promised reading sequence.

## Implementation references

Published 0.5.1 source: [occular/__init__.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/__init__.py), [occular/tables.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/tables.py), [occular/layout.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/layout.py).
