**English** · [Русский](PDFs-and-coordinates-RU)

# PDFs and line coordinates

Occular-OCR chooses a method for each page. If the PDF text layer contains even one nonempty line, the library extracts that layer. Otherwise, it renders the page as an image and runs OCR.

## Get the text

For PDFs, `ocr()` returns a list of strings. Each string contains one page’s full text, including line breaks.

```python
from occular import ocr

for number, text in enumerate(ocr("scan.pdf"), start=1):
    print(f"Page {number}")
    print(text)
```

## Check whether OCR ran

Download two versions of the same contract, [text.pdf](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/text.pdf) with a text layer and [scan.pdf](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/scan.pdf) with a scanned image. Call `process_pdf()` and compare the `method` field on the first page of each file.

```python
from occular import OCRPipeline, Settings

reader = OCRPipeline(Settings(deskew=False))
pages = {}

for filename in ("text.pdf", "scan.pdf"):
    page = reader.process_pdf(filename, dpi=300, workers=1)[0]
    pages[filename] = page
    print(filename, page["page"], page["method"])
```

```text
text.pdf 1 text
scan.pdf 1 ocr
```

| Method | Text source | Coordinate units |
|---|---|---|
| `text` | PDF text layer | PDF points |
| `ocr` | Rendered page | Pixels in the processed image |

These examples disable deskewing so you can draw OCR boxes on the original page image.

## Why only the page number appears

In `mixed.pdf`, an image of the contract fills most of the page. Only the page number is in the text layer.

![Scanned contract with only the page number in the text layer](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/mixed-page.png)

You can use PyMuPDF to create `mixed.pdf` from `scan.pdf`.

```python
import pymupdf

with pymupdf.open("scan.pdf") as doc:
    doc[0].insert_text((295, 820), "1", fontsize=11)
    doc.save("mixed.pdf")
```

One digit is enough to trigger `text` mode, so the default call returns only `1`. Pass `force_ocr=True` to read the entire contract.

```python
for force in (False, True):
    page = reader.process_pdf("mixed.pdf", force_ocr=force, workers=1)[0]
    print(page["method"], len(page["results"]))
```

```text
text 1
ocr 41
```

The second number is the line count. `force_ocr=True` applies to all pages in the file. It also helps with rescanned documents that have an outdated text layer. The original PDF stays unchanged.

## Draw line boxes on an image

The `quad` field contains the four corners of a line’s bounding box. Each point gives the horizontal distance from the left edge and the vertical distance from the top edge of the page.

Compare the first corner of the title box in both versions of the contract using the `pages` dictionary from the example above.

```python
for filename, page in pages.items():
    x, y = page["results"][0]["quad"][0]
    print(filename, round(x, 1), round(y, 1))
```

```text
text.pdf 156.3 58.6
scan.pdf 649.5 252.1
```

The colored dot marks the top-left corner of the title box. Dashed lines show its coordinates relative to the page origin (0, 0). Gray boxes mark the other lines in this excerpt.

![Title coordinates in PDF points and pixels at 300 DPI](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/pdf-coordinates.png)

One inch equals 72 PDF points. Multiply both coordinates by `dpi / 72` to convert points to pixels. Use `72 / dpi` for the reverse conversion.

At 300 DPI, the first point from the text layer maps to **(651.4, 244.0)** pixels. The OCR detector placed the corner at **(649.5, 252.1)**. The boxes differ slightly because one comes from the PDF text layer and the other from the model’s prediction on the image.

### Convert all four corners to pixels

```python
def quad_in_pixels(page, line, dpi):
    scale = dpi / 72 if page["method"] == "text" else 1
    return [(round(x * scale), round(y * scale)) for x, y in line["quad"]]

for filename, page in pages.items():
    quad = quad_in_pixels(page, page["results"][0], dpi=300)
    print(filename, quad[0])
```

```text
text.pdf (651, 244)
scan.pdf (650, 252)
```

This example assumes an unrotated, uncropped page. Render the image at the same resolution used for OCR. If deskewing rotated the page, the coordinates refer to the corrected image. When mapping text layer coordinates, also account for any rotation in the PDF metadata.

## Processing options

- `dpi` sets the rendering resolution. The default is 300 DPI. Higher resolutions use more memory.
- `workers` sets the number of processes for page processing. The examples use `workers=1` to process pages sequentially.
- In 0.5.2, [render PDF pages as images](https://github.com/Bodhi42/Occular-ocr/wiki/Recipes#straighten-photographed-pages-in-a-pdf) before correcting orientation or page curvature.

[Preprocessing](https://github.com/Bodhi42/Occular-ocr/wiki/Preprocessing) · [Performance](https://github.com/Bodhi42/Occular-ocr/wiki/Performance-and-GPU) · [Python API](https://github.com/Bodhi42/Occular-ocr/wiki/Python-API)
