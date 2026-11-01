# Read columns in the right order

On a two-column page, reading straight across can mix unrelated sentences. Reading order tells Occular to finish one text block before moving to the next.

## Compare the first lines in both modes

The example prints the first eight lines from each mode. With reading order enabled, the left article continues instead of alternating with the right column.

![Read columns in order: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-reading-order.png)

[Download notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Reading-order.ipynb) · [columns.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/columns.png)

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

## Find the page areas yourself

This draws the returned regions with ordinary Matplotlib rectangles.

![Locate page regions: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-layout-regions.png)

[Download notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Layout-regions.ipynb) · [invoice.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/invoice.png)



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
