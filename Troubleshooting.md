**English** · [Русский](Troubleshooting-RU)

# Troubleshooting

| Symptom | What to check first |
|---|---|
| Missing PDF text or every line has confidence 1.0 | [Where the page text came from](#pdf-text-layer) |
| Page is sideways or lines slope | [Rotation and skew](#rotation-and-skew) |
| Columns are interleaved or table cells are missing | [Reading order and tables](#reading-order-and-tables) |
| Boxes do not line up with text | [Coordinates](#coordinates) |
| Missing line or incorrectly recognized word | [Detection and recognition](#detection-and-recognition) |
| Out of memory, missing weights, or OCR fails to start | [Startup and resources](#startup-and-resources) |

## PDF text layer

A PDF may contain text from an earlier OCR run. Sometimes only the page number is in the text layer and the rest appears solely in the scanned image. Occular OCR uses the existing text layer by default.

Check the page’s `method` field. Download [check_pdf.py](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/check_pdf.py) and [text.pdf](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/text.pdf) into one folder. Open a terminal there and run both commands.

```bash
python check_pdf.py text.pdf
python check_pdf.py text.pdf --force-ocr
```

```text
Страница 1 · text · строк 40
Страница 1 · ocr · строк 42
```

The script prints the page number (Страница), method, and line count (строк).

- `text` means the library extracted existing text. Every extracted line has `confidence=1.0`.
- `ocr` means the library read the page image. Line breaks can differ, so the line count alone cannot tell you whether the text is complete.

Replace `text.pdf` with your document path. If the affected page shows `text`, compare the passage in question with the result of forcing OCR.

```python
from occular import OCRPipeline

reader = OCRPipeline()
pages = reader.process_pdf("text.pdf", force_ocr=True, workers=1)
for line in pages[0]["results"]:
    print(line["text"])
```

`force_ocr=True` applies to the entire document. The original PDF stays unchanged.

## Rotation and skew

**The page is sideways or upside down.** For photos, enable orientation detection for the entire page.

```python
from occular import ocr

print(ocr("photo.jpg", orientation=True))
```

**Lines slope slightly.** Check that `deskew=True` is still enabled. If the lines curve near a book’s spine, try `unwarp=True`.

**The scan is inside a PDF.** In 0.5.2, `process_pdf()` skips `orientation` and `unwarp` even with `force_ocr=True`. Save the page as a PNG and process it as an image.

[More about preprocessing](https://github.com/Bodhi42/Occular-ocr/wiki/Preprocessing)

## Reading order and tables

**Lines from adjacent columns are interleaved.** Check that `reading_order=True` is enabled. For PDF pages with `method="text"`, the library reads the text layer. Run OCR with `force_ocr=True` to apply the reading order model.

**You got text but no cells.** Create `reader = OCRPipeline(tables=True)` and request the table structure.

| Document | Where to find tables |
|---|---|
| Image | `reader.process_image("page.png").tables` |
| First PDF page | `reader.process_pdf("document.pdf", workers=1)[0]["tables"]` |

If the list is empty, inspect the page as a separate image. Check that the entire table is in frame and column boundaries are visible.

[Reading order](https://github.com/Bodhi42/Occular-ocr/wiki/Layout-and-reading-order) · [Tables](https://github.com/Bodhi42/Occular-ocr/wiki/Tables)

## Coordinates

If the offset increases toward the page edge, check the scale first.

- With `method="text"`, coordinates are in PDF points. Multiply by 2 for a 144 DPI image. For other resolutions, use `dpi / 72`.
- With `method="ocr"`, coordinates are already in pixels. Render the page at the same DPI you passed to `process_pdf()`.

If the boxes appear rotated relative to the text, try `deskew=False`. For a photo, also disable `orientation` and `unwarp` temporarily to see whether preprocessing shifted the lines.

[Box overlay examples](https://github.com/Bodhi42/Occular-ocr/wiki/PDFs-and-coordinates)

## Detection and recognition

Call `ocr_detailed()` and look for a `quad` box around the line in question.

**No box.** Check that the entire line is visible. For small print in a PDF, try increasing the rendering resolution from 300 to 400 DPI. Add `force_ocr=True` if the page has a text layer.

**The box is present but a word is incorrect.** Check the selected language. Run `lm=True` and `lm=False` on the same image. Compare the word against the original because the two modes calculate confidence differently.

[Language model and confidence](https://github.com/Bodhi42/Occular-ocr/wiki/Decoding-and-confidence)

## Startup and resources

**A large PDF exhausts memory.** Start with `reader.process_pdf("document.pdf", workers=1)`. If that works, try two workers and compare memory usage.

**A model fails to load offline.** Run `from occular import model_info` followed by `model_info()` in the environment where you run OCR. Check the file paths. Tables, page rotation, and UVDoc require additional weights. [Prepare the models](https://github.com/Bodhi42/Occular-ocr/wiki/Models-and-offline-use)

**Python reports an unexpected argument.** Check where you passed it. For example, set `tables` when creating `OCRPipeline` and pass `dpi`, `workers`, and `force_ocr` to `process_pdf()`. [Python API reference](https://github.com/Bodhi42/Occular-ocr/wiki/Python-API)

**Import fails.** Check the package version and dependencies in the environment that runs your application.

```bash
python -m pip show occular-ocr
python -m pip check
```

If the problem persists, [open an issue on GitHub](https://github.com/Bodhi42/Occular-ocr/issues/new). Include the Python and Occular OCR versions, operating system, minimal code example, expected result, and full error message. Use a sample document free of personal or confidential information.
