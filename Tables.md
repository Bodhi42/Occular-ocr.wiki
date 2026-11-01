# Get a table out of a document

Keep invoice values in their rows and columns with `tables=True`.

```python
from occular import ocr

print(ocr("invoice.png", tables=True))
```

## The detected grid and its cells

This invoice contains a bank-details table and an item table. The notebook selects the last table, prints its grid size and cells, and displays its crop. Deskew is disabled here to keep the crop aligned with the original image.

![Read cells from an invoice: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-tables.png)

[Download notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Tables.ipynb) · [invoice.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/invoice.png)

## Need to use the cells in your app?

```python
from occular import ocr_detailed

lines = ocr_detailed("invoice.png", tables=True)
for table in lines.tables:
    for cell in table["cells"]:
        print(cell["r"], cell["c"], cell["text"])
```

`r` is the row number and `c` is the column number. Both start at **0**. A cell spanning several rows or columns also has `rowspan` and `colspan`.

**Check merged headings and totals.** A detected table can still have an incorrect grid or text assigned to the wrong cell.

[Save tables as JSON or CSV →](Recipes#save-a-table-as-csv)

<details>
<summary>PDFs, merged cells and JSON export</summary>

For images, `lines.tables` holds the tables. For PDFs, each page has its own `page["tables"]` list.

Markdown and CSV cannot preserve merged-cell structure. Keep JSON when the spans matter. Also, `json.dumps(lines)` drops the image result's `.tables` attribute: [use this JSON recipe](Recipes#save-text-and-tables-as-json).

[Table data formats and the standalone detector →](Technical-notes#tables)

</details>
