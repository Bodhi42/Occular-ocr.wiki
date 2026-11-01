# Read columns in the right order

On a two-column page, reading straight across can mix unrelated sentences. Reading order tells Occular to finish one text block before moving to the next.

![A two-column page: top-to-bottom sorting mixes the columns, while reading order groups each column](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/reading-order.svg)

**It's already on.** Start with the normal call:

```python
from occular import ocr

print(ocr("two-columns.png"))
```

The layout model finds page areas such as paragraphs and headings. Another model uses those areas to decide what should come next. Complex pages can still need checking.

## Want to find those areas yourself?

```python
from occular import LayoutDetector

page = LayoutDetector().detect("page.png")
for area in page.regions:
    print(area.label, area.bbox)
```

For example, an area may be labeled `Text`, `Table` or `Picture`. Its box tells you where it is on the image.

Finding a `Table` area doesn't recover its cells. For that, [turn on table recognition](Tables). Finding a `Form` area doesn't extract named form fields.

<details>
<summary>Compare with simple top-to-bottom output</summary>

```python
from occular import ocr

print(ocr("two-columns.png", reading_order=False))
```

This changes the ordering stage. Layout labels do not tell OCR to skip pictures or remove text.

Existing-text PDF extraction bypasses layout-based OCR ordering. [PDF behavior →](PDFs-and-coordinates)

[All labels, boxes and scores →](Technical-notes#layout)

</details>
