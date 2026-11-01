# What happens when you call OCR?

Imagine reading an invoice. You find the lines, read the words, then decide which paragraph or column comes next. Occular follows the same broad steps:

1. **Find text.** Locate the text lines on the page.
2. **Read it.** Turn each line image into characters.
3. **Put it in order.** Arrange the lines into readable text.

For a normal scan, all of this happens with one call:

```python
from occular import ocr

print(ocr("scan.png"))
```

## The lines the reader found

Green outlines mark detected text lines. The text above the image comes from OCR. This drawing example uses `deskew=False` so its boxes stay aligned with the input.

![Find and read text lines: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-text-lines.png)

[Download notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Text-lines.ipynb) · [receipt.jpg](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt.jpg)


## What do the extra features add?

| Feature | Example of when it helps |
|---|---|
| [Deskew](Preprocessing) | A scan leans a few degrees |
| [Orientation](Preprocessing) | A photo is sideways or upside down |
| [Dewarp](Preprocessing) | Lines bend around the spine of a book |
| [Reading order](Layout-and-reading-order) | A page has two columns |
| [Tables](Tables) | You need to keep invoice items in their cells |
| [Language model](Decoding-and-confidence) | Some letters are blurry and word context helps |

**Layout analysis** finds larger areas such as paragraphs, tables and pictures. It helps organize the page. You can also [get these areas yourself](Layout-and-reading-order).

## One useful way to debug

A missing line, a misspelled word and mixed-up columns are different problems. Look at [the troubleshooting page](Troubleshooting) to choose what to change first.
