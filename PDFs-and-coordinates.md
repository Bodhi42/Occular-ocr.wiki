# PDFs, text layers and coordinates

## Extract existing text or run OCR?

```python
from occular import OCRPipeline

pipeline = OCRPipeline()
pages = pipeline.process_pdf("document.pdf", dpi=300, workers=1)
for page in pages:
    print(page["page"], page["method"])
```

By default, a page containing any nonempty extracted text lines uses `method="text"`. Other pages are rendered and use `method="ocr"`. Page numbers are one-based and results are returned in document order even when OCR runs in parallel.

This is a presence check, not a quality or completeness check. A page with an incorrect old OCR layer, a text watermark, or a small amount of selectable text over a scanned body can take the text-extraction path and leave image text unread.

```python
from occular import OCRPipeline

pipeline = OCRPipeline()
pages = pipeline.process_pdf(
    "document.pdf", force_ocr=True, dpi=300, workers=1
)
```

Forced OCR reads the rendered page. It returns recognition results; it does not modify the original PDF or replace its text layer.

## Coordinate systems

| Input/path | Units | Coordinate frame |
|---|---|---|
| `process_image()` | Image pixels | Chosen image after preprocessing |
| PDF `method="ocr"` | Rendered image pixels | Rendered page after deskew |
| PDF `method="text"` | PDF points, 72 per inch | Coordinates reported by the PDF text extractor |
| Direct `LayoutDetector.detect(image)` | Image pixels | Exact image passed to `detect()` |
| Integrated tables | Same units/frame as that page's line output | Table geometry is scaled to match the lines |

For an untransformed rendered PDF page:

`pixels = PDF_points * dpi / 72`

At 300 DPI, one PDF point is about 4.167 pixels. To convert pixel coordinates back to points, multiply by `72 / dpi`. This handles scale only. Deskew, PDF page rotation/cropping and external transformations require their own coordinate mapping. Do not overlay OCR boxes on a PDF by applying this scale and assuming every other transform is absent.

The same PDF can contain `text` and `ocr` pages with different units. Record `method` alongside every exported page. Text extraction uses confidence `1.0` as a placeholder, not as a measured recognition score.

## Which settings affect each PDF path?

| Feature | Extracted text page | OCR page in 0.5.1 |
|---|---|---|
| Recognizer, languages, LM | No recognition | Applied |
| Deskew | No | Applied |
| Page orientation | No | Not applied by the PDF OCR path |
| UVDoc dewarp | No | Not applied by the PDF OCR path |
| Layout reading order | No; extraction is sorted top to bottom | Applied when enabled |
| Tables | Detected from a render; attached to extracted lines in points | Detected and attached in processed-image pixels |

`force_ocr=True` does not add missing orientation/dewarp steps. Render pages to image files and call `process_image()` when these features are required. [Recipes](Recipes) contains a version-specific example.

## DPI and memory

300 DPI is the default. Lowering it can save time and memory but may lose small text. Increasing it creates more pixels and can increase memory without improving recognition if the source scan is already blurry. Doubling DPI approximately quadruples image pixel count.

Begin with `workers=1`; then test two or four workers on your actual pages. Automatic workers consider task count, available CPUs and an estimate of available memory. Each process loads its own models. See [Performance and GPU](Performance-and-GPU).

## PDF backend and output scope

Published 0.5.1 uses PyMuPDF for opening, rendering and extracting text from PDFs. This Wiki does not describe local alternative-backend experiments. The library returns text and structured OCR data, not a newly saved searchable PDF. Password-protected documents have no password parameter in the public API; prepare an authorized readable copy before processing.

## Implementation references

Published 0.5.1 source: [occular/pipeline.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/pipeline.py).
