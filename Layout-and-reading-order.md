**English** · [Русский](Layout-and-reading-order-RU)

# Page layout and reading order

The newspaper headline “Речной вокзал откроют после ремонта в мае” (“River terminal to reopen in May after renovations”) spans two lines. Sorting by vertical position alone inserts an ice warning from the adjacent column just before the final word, “мае” (“May”).

By default, Occular-OCR uses page layout to determine reading order. The setting is `reading_order=True`.

## Compare line order

The numbers in the margins show line positions in the OCR output. In both versions, the newspaper name and issue details come first.

![Line order with layout analysis off and on](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/reading-order.png)

With `reading_order=False`, the headline occupies positions **4 and 6**. Line 5 comes from the right column. With `reading_order=True`, the headline occupies consecutive positions **3 and 4**, followed by the article about the terminal.

### Compare both modes on the same image

Download [columns.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/columns.png) and place it next to the script.

```python
from occular import ocr_detailed

plain = ocr_detailed("columns.png", reading_order=False)
ordered = ocr_detailed("columns.png", reading_order=True)

for lines in (plain, ordered):
    for n, line in enumerate(lines, start=1):
        if line["text"].startswith("Речной вокзал") or line["text"] == "мае":
            print(n, line["text"])
    print()
```

```text
4 Речной вокзал откроют после ремонта в
6 мае

3 Речной вокзал откроют после ремонта в
4 мае
```

In this example, Occular-OCR 0.5.2 returned the same 79 lines in both modes. Only their order changed.

## How the library determines reading order

The layout model detects headings, paragraphs, tables, and other regions. In this newspaper excerpt, blue marks headings and green marks text blocks.

![Page regions using coordinates from LayoutDetector](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/layout-blocks.png)

1. For each line, the library calculates the fraction of its area covered by each candidate block.
2. It assigns the line to the block with the highest coverage if that coverage exceeds 30%. Otherwise, the line becomes a separate block.
3. The reading order model arranges the blocks. Lines within a block run from top to bottom.

### Find the block a line belongs to

With `reading_order` enabled, `ocr_detailed()` adds a region index (`layout_region`) and type (`layout_label`) to each line. Consider lines 3–5 from the previous example.

```python
for n, line in enumerate(ordered[2:5], start=3):
    print(n, line["layout_region"], line["layout_label"])
```

```text
3 21 SectionHeader
4 21 SectionHeader
5 1 Text
```

Both headline lines belong to region 21, and the article starts in region 1. The region index is the position in the detector’s list. The sequence of lines in `ordered` gives the reading order. Both fields are `None` for unmatched lines.

## Get page regions for your application

Call `LayoutDetector` directly if you only need region coordinates and types. This skips text recognition.

```python
from occular import LayoutDetector

page = LayoutDetector().detect("columns.png")
print(page.width, page.height)

for region in page.regions[:2]:
    box = tuple(round(v) for v in region.bbox)
    print(region.label, round(region.score, 2), box)
```

```text
1654 2339
Text 0.97 (141, 1388, 802, 1607)
Text 0.97 (141, 386, 800, 606)
```

| Field | Meaning |
|---|---|
| `label` | Region type, such as `Text`, `SectionHeader`, `Table`, or `Picture` |
| `score` | Detector confidence for the region |
| `bbox` | Top-left and bottom-right corners in pixels, `(x1, y1, x2, y2)` |

For a `Table` region, the detector returns the bounds of the entire table. Enable [table recognition](https://github.com/Bodhi42/Occular-ocr/wiki/Tables) to get individual cells.

When extracting an existing text layer from a [PDF](https://github.com/Bodhi42/Occular-ocr/wiki/PDFs-and-coordinates), the library skips the OCR reading order model.

[Python API](https://github.com/Bodhi42/Occular-ocr/wiki/Python-API) · [Region types](https://github.com/Bodhi42/Occular-ocr/wiki/Technical-notes#layout)
