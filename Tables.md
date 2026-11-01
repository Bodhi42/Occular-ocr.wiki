# Get a table out of a document

Suppose an invoice contains this:

| Item | Quantity |
|---|---|
| Paper | 2 |
| Pens | 3 |

You want to keep the relationship between each item and its quantity. Turn on tables:

```python
from occular import ocr

print(ocr("invoice.png", tables=True))
```

Occular looks for the table, works out its rows and columns, and puts the recognized text into cells. The text output uses Markdown tables, like the example above.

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
