# Tables

Table processing adds structure to recognized text: table boxes, row and column bands, merged cells and cell text. Enable it for invoices, statements and other documents whose cell relationships matter.

```python
from occular import ocr

print(ocr("invoice.png", tables=True))
```

Plain-text output contains Markdown tables where their first associated line occurs. Ordinary surrounding text remains in the output.

## Keep the complete structured output

```python
import json
from pathlib import Path
from occular import OCRPipeline, Settings

pipeline = OCRPipeline(Settings(tables=True))
lines = pipeline.process_image("invoice.png")
tables = getattr(lines, "tables", [])

for index, table in enumerate(tables):
    print(index, table["n_rows"], table["n_cols"])
    for cell in table["cells"]:
        print(cell["r"], cell["c"], cell["rowspan"], cell["colspan"], cell["text"])

payload = {"results": list(lines), "tables": tables}
Path("invoice.json").write_text(
    json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
)
```

For images, tables are attached as `.tables` to a list-like `PageResult`. **`json.dumps(lines)` serializes only the lines**, so explicitly include the tables as above. For PDF pages, tables are already stored under each page's `"tables"` key. The CLI handles the image envelope when `--tables --out ...` is used.

## What each record means

| Field | Meaning |
|---|---|
| Table `bbox` | `[x0, y0, x1, y1]` in the same coordinate system as the associated lines |
| Table `confidence` | Table detection score; not the accuracy of cell text |
| `n_rows`, `n_cols` | Predicted grid dimensions |
| `rows`, `cols` | Row/column coordinate bands |
| Cell `r`, `c` | Zero-based anchor row and column |
| `rowspan`, `colspan` | Number of grid positions covered by the cell |
| Cell `text` | Recognized line content assigned to that cell |
| Line `table` | Zero-based index into the page's tables |
| Line `cell` | Anchor and span metadata of the assigned cell |
| Line `split` | Present and true for a line split at predicted cell boundaries |

Table confidence, line OCR confidence and layout-region confidence measure different model decisions. They are not interchangeable.

## How it works

1. A dedicated detector locates tables on the processed page image.
2. A structure model predicts rows and columns; a merge model predicts merged cells. Tall tables use overlapping strips for row recovery.
3. OCR lines crossing cell boundaries can be split near boundaries. Their pieces are derived from the original recognized text.
4. Lines are assigned to cells using their geometry. Cell text is composed from the assigned pieces.

The layout detector's `Table` label is independent of the dedicated table pipeline. Finding a layout region does not prove that a valid cell grid has been recovered.

## Geometry without OCR

```python
import cv2
from occular import TableRecognizer

image_bgr = cv2.imread("invoice.png")
if image_bgr is None:
    raise FileNotFoundError("invoice.png")

recognizer = TableRecognizer(num_threads=4, merge=True)
structures = recognizer(image_bgr)
for table in structures:
    print(table["bbox"], len(table["rows"]), len(table["cols"]))
```

The low-level API expects **BGR**, unlike `LayoutDetector` NumPy input, which expects RGB. Low-level `bbox` includes five values `(x0, y0, x1, y1, score)`. The integrated OCR table record separates its four-value box from `confidence`.

`detect(image_bgr)` returns boxes only. `structure(table_crop_bgr)` predicts a grid for an already cropped table, with coordinates relative to the crop. The standalone recognizer does not recognize or attach text. With `merge=False`, low-level structure results have an empty `cells` list rather than inferred merged cells.

## Limitations to check

Borderless tables, decorative rules, nested layouts, faint scans and cells with little text can produce incorrect grids. Check empty cells, totals, merged headings and rows near page boundaries. A table spanning several PDF pages is not automatically merged into one logical table.

Markdown cannot represent real row/column spans. Merged-cell text is placed at its top-left grid position and covered positions are left empty; use JSON when spans matter. A JSON table is not an Excel workbook, and no formulas or numeric types are inferred. See [Recipes](Recipes) for CSV export.

## Implementation references

Published 0.5.1 source: [occular/tables.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/tables.py), [occular/pipeline.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/pipeline.py).
