**English** · [Русский](Recipes-RU)

# Recipes

| Task | Example | Output |
|---|---|---|
| Pass text, coordinates, and cells to an application | [Invoice to JSON](#save-text-and-tables-as-json) | One file per image |
| Open tables in Excel or LibreOffice | [JSON to CSV](#save-a-table-as-csv) | One file per table |
| Read photographs stored in a PDF | [PDF to TXT](#straighten-photographed-pages-in-a-pdf) | One file per page |

The first two recipes use the [invoice](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/invoice.png) from [Table recognition](https://github.com/Bodhi42/Occular-ocr/wiki/Tables). It contains two tables, one for bank details and one for services. Run OCR once. If you already have [invoice.json](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/invoice.json), skip to CSV export.

![Invoice with the bank details and services tables highlighted](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/invoice-tables.png)

## Save text and tables as JSON

Place [export_invoice.py](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/export_invoice.py) next to `invoice.png` and run `python export_invoice.py` from that directory.

```python
import json
from pathlib import Path

from occular import ocr_detailed

lines = ocr_detailed("invoice.png", tables=True, deskew=False, num_threads=2)
data = {"results": list(lines), "tables": lines.tables}
Path("invoice.json").write_text(
    json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
)
```

The resulting `invoice.json` has two fields.

- `results` contains 64 lines with text, coordinates, and confidence scores.
- `tables` contains two tables with their bounds, grid dimensions, and cell contents. The `rowspan` and `colspan` fields tell you how many rows and columns each cell covers.

For an image, the result stores tables in `lines.tables`. Saving only `list(lines)` loses the table structure. This scan is straight, so we disabled `deskew` to keep coordinates aligned with the original image.

## Save a table as CSV

Download [export_csv.py](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/export_csv.py) into the folder containing `invoice.json` and run `python export_csv.py`. This step uses only the Python standard library.

```python
import csv
import json
from pathlib import Path

data = json.loads(Path("invoice.json").read_text(encoding="utf-8"))
for number, table in enumerate(data["tables"], start=1):
    rows = [[""] * table["n_cols"] for _ in range(table["n_rows"])]
    for cell in table["cells"]:
        rows[cell["r"]][cell["c"]] = cell["text"]

    path = Path(f"table-{number}.csv")
    with path.open("w", encoding="utf-8-sig", newline="") as file:
        csv.writer(file, delimiter=";").writerows(rows)
    print(path, table["n_rows"], "×", table["n_cols"])
```

| File | Contents | Rows × columns |
|---|---|---|
| [table-1.csv](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/table-1.csv) | Bank details | 4 × 3 |
| [table-2.csv](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/table-2.csv) | Services, quantities, prices, and totals | 5 × 6 |

The first item in `table-2.csv` looks like this.

```text
1;Транспортно-экспедиционные услуги по маршруту Нижний Новгород — Казань;4;рейс;18 500,00;74 000,00
```

If Excel opens each row in a single column, select the semicolon delimiter and UTF-8 encoding when importing. This keeps decimal commas inside cells. Import bank account numbers and other long identifiers as text to preserve every digit.

CSV stores a merged cell’s text in its top-left position. Keep the JSON file if you need to reconstruct the merged cells.

## Straighten photographed pages in a PDF

In Occular OCR 0.5.2, `process_pdf()` skips page rotation and unwarping. For photos inside a PDF, render each page as a PNG and pass it to `get_text()`. For images, this method calls `process_image()` with the pipeline settings.

Download [pdf_to_txt.py](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/pdf_to_txt.py) and run it on your document. To test the script, try [text.pdf](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/text.pdf) from the PDF guide. It contains a single straight page with a text layer. The script reads the page again from the rendered image.

```bash
python pdf_to_txt.py text.pdf
```

Here is the main part of the script for `text.pdf`.

```python
from pathlib import Path
from tempfile import TemporaryDirectory

import pymupdf
from occular import OCRPipeline

reader = OCRPipeline(orientation=True, unwarp=True, num_threads=2)
output = Path("text-txt")
output.mkdir(exist_ok=True)

with pymupdf.open("text.pdf") as doc, TemporaryDirectory() as folder:
    image = Path(folder) / "page.png"
    for number, page in enumerate(doc, start=1):
        page.get_pixmap(dpi=300, colorspace=pymupdf.csRGB, alpha=False).save(str(image))
        text = reader.get_text(str(image))
        path = output / f"page-{number:03}.txt"
        path.write_text(text, encoding="utf-8")
```

The first page’s text goes to `text-txt/page-001.txt`. Running the script again overwrites files with matching names. The script removes the temporary image and leaves the original PDF unchanged.

If you only need page rotation, keep `orientation=True` and set `unwarp=False`. With `unwarp=True`, the library runs OCR twice to compare the page before and after flattening.

[Preprocessing](https://github.com/Bodhi42/Occular-ocr/wiki/Preprocessing) · [Models and offline use](https://github.com/Bodhi42/Occular-ocr/wiki/Models-and-offline-use)
