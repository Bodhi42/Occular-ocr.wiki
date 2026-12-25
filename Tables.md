**English** · [Русский](Tables-RU)

# Table recognition

The first item on the invoice lists four trips at 18,500 rubles each. The unit price and total each span two lines on the scan. With `tables=True`, Occular-OCR collects the text in each cell and preserves its position in the table.

Table recognition is off by default. Download [invoice.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/invoice.png) to follow along.

## Tables in document text

`ocr()` inserts tables into the document text as Markdown.

```python
from occular import ocr

text = ocr("invoice.png", tables=True, deskew=False)
print(text)
```

The first invoice item appears as follows.

```text
| 1 | Транспортно-экспедиционные услуги по маршруту Нижний Новгород — Казань | 4 | рейс | 18 500,00 | 74 000,00 |
```

## Access tables separately

`ocr_detailed()` returns the document’s lines. For images, `lines.tables` holds the detected tables. These examples disable deskewing so the coordinates match the original scan.

```python
from occular import ocr_detailed

lines = ocr_detailed("invoice.png", tables=True, deskew=False)

for i, table in enumerate(lines.tables):
    print(f"Table {i} — {table['n_rows']} × {table['n_cols']}")
```

```text
Table 0 — 4 × 3
Table 1 — 5 × 6
```

![Bounds of the bank details and invoice items tables](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/invoice-tables.png)

The first table contains bank details and the second lists services. Other invoices may use a different order. To find the services table, look for the headers “Цена” (unit price) and “Сумма” (amount).

```python
def is_item_table(table):
    headers = {
        cell["text"].strip().casefold()
        for cell in table["cells"]
        if cell["r"] == 0
    }
    return {"цена", "сумма"} <= headers

items = next((t for t in lines.tables if is_item_table(t)), None)
if items is None:
    raise ValueError("No table with headers «Цена» and «Сумма» found")
```

## Read a cell

Row and column indices start at zero. On this invoice, row `r=0` holds the headers and `r=1` lists the first service. Orange highlights the number of trips, price per trip, and total.

![Row and column indices in the services table](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/invoice-cells.png)

Build a dictionary to look up cells by row and column. The column numbers here are specific to this invoice template.

```python
cells = {(cell["r"], cell["c"]): cell["text"] for cell in items["cells"]}

print("Quantity", cells[1, 2])
print("Unit price", cells[1, 4])
print("Amount", cells[1, 5])
```

```text
Quantity 4
Unit price 18 500,00
Amount 74 000,00
```

Cell values are strings. Convert them to numbers before doing arithmetic.

## Merged cells

In the last row of the bank details, the empty cell on the right spans two columns. It has a single address, `(3, 1)`.

![A cell spanning two columns in the last row of the bank details table](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/invoice-merge.png)

| Field | Example value | Meaning |
|---|---|---|
| `r` | 3 | Top row index |
| `c` | 1 | Leftmost column index |
| `rowspan` | 1 | Number of rows covered |
| `colspan` | 2 | Number of columns covered |
| `text` | `""` | Cell text |

Markdown places the text of a merged cell in the top-left position and leaves the remaining positions empty. Save the table structure as JSON to preserve the spans.

```python
import json
from pathlib import Path

Path("tables.json").write_text(
    json.dumps(lines.tables, ensure_ascii=False, indent=2),
    encoding="utf-8",
)
```

## Tables in PDFs

For a PDF, `ocr_detailed()` returns a list of pages. Each page stores its tables in `page["tables"]`.

```python
from occular import ocr_detailed

pages = ocr_detailed("document.pdf", tables=True)
for number, page in enumerate(pages, start=1):
    print(f"Page {number} — tables {len(page.get('tables', []))}")
```

[PDFs and coordinates](https://github.com/Bodhi42/Occular-ocr/wiki/PDFs-and-coordinates) · [Export to CSV](https://github.com/Bodhi42/Occular-ocr/wiki/Recipes#save-a-table-as-csv) · [Python API](https://github.com/Bodhi42/Occular-ocr/wiki/Python-API)
