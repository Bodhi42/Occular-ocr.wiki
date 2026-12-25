**English** · [Русский](Python-API-RU)

# Python API

Use `ocr()` for plain text or `ocr_detailed()` for line coordinates and confidence scores. When processing multiple files, create one `OCRPipeline` instance to reuse the loaded models.

| Result | Single call | With OCRPipeline |
|---|---|---|
| Image text | `ocr(path)` | `reader.get_text(path)` |
| PDF text by page | `ocr(path)` | `reader.get_text(path)` |
| Image lines with coordinates | `ocr_detailed(path)` | `reader.process_image(path)` |
| PDF pages with lines and coordinates | `ocr_detailed(path)` | `reader.process_pdf(path)` |

Download the [receipt header](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-header-pao.png) and the [PDF contract](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/text.pdf) for these examples. Save both files next to your script.

## Get the text

```python
from occular import ocr

text = ocr("receipt-header-pao.png", deskew=False)
print(text)
```

```text
СУПЕРМАРКЕТ «ВОЛГА-МАРКЕТ»
ул. Белинского, 32
ПАО «Волга-Ритейл»
ИНН 5260998741
```

For an image, `ocr()` returns one string with line breaks. For a PDF, it returns one string per page in a list. The receipt is already straight, so the examples disable `deskew`.

## Coordinates and confidence

Call `ocr_detailed()` on the same image. Indexing starts at zero, so `lines[2]` holds the third line.

```python
from occular import ocr_detailed

lines = ocr_detailed("receipt-header-pao.png", deskew=False)
line = lines[2]

print(line["text"])
print(round(line["confidence"], 4))
print([(round(x), round(y)) for x, y in line["quad"]])
```

```text
ПАО «Волга-Ритейл»
0.9969
[(108, 122), (406, 122), (406, 145), (108, 145)]
```

![Third line of the receipt and its OCR result fields](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/receipt-api.png)

- `text` holds the recognized line.
- `confidence` is the recognizer’s score. A score of 0.99 does not guarantee that 99 out of 100 such lines are correct.
- `quad` holds the four corners of the box. Image coordinates are in pixels from the top-left corner of the processed page. The example rounds them only for display.

With layout analysis enabled, `layout_region` and `layout_label` link a line to a page region. With `tables=True`, lines inside tables also have `table` and `cell` fields. Use `line.get("layout_label")` to read an optional field.

## Configure a reusable pipeline

```python
from occular import OCRPipeline, Settings

reader = OCRPipeline(Settings(deskew=False))

for path in ("receipt-header-pao.png", "text.pdf"):
    result = reader.get_text(path)
    pages = [result] if isinstance(result, str) else result
    for number, text in enumerate(pages, start=1):
        print(path, number, text.partition("\n")[0])
```

For images, `reader.process_image(path)` returns the same list of lines and coordinates as `ocr_detailed(path)`. To get both text and boxes in one pass, read `line["text"]` for each line.

## PDF coordinates

PDF results have one more level of nesting. Select a page, then a line from `results`.

```python
pages = reader.process_pdf("text.pdf", dpi=300, workers=1)
page = pages[0]

print(page["page"], page["method"])
if page["results"]:
    print(page["results"][0]["text"])
```

```text
1 text
ДОГОВОР ВОЗМЕЗДНОГО ОКАЗАНИЯ УСЛУГ № 42/ПС
```

The first page has index `0` and a `page` value of `1`. Check `method` to determine the coordinate units.

- `text` means the library extracted text from the PDF. Coordinates are in PDF points. These lines receive `confidence=1.0` without any assessment of text quality.
- `ocr` means the library read the rendered page image. Coordinates are in pixels.

[Coordinate conversion and mixed PDF examples](https://github.com/Bodhi42/Occular-ocr/wiki/PDFs-and-coordinates)

### PDF processing options

For PDFs, `reader.process_pdf()` and `reader.get_text()` accept these options.

| Parameter | Default | Purpose |
|---|---|---|
| `dpi` | `300` | Resolution used to render pages for OCR |
| `force_ocr` | `False` | Run OCR on every page, even when a text layer exists |
| `workers` | `None` | Choose the number of processes automatically. Set to `1` for sequential processing |

## Recognition options

Pass the first nine options to `ocr()`, `ocr_detailed()`, or `Settings`. Set `unwarp` and `detector` when creating a pipeline.

| Parameter | Default | Purpose |
|---|---|---|
| `deskew` | `True` | [Correct skew](https://github.com/Bodhi42/Occular-ocr/wiki/Preprocessing) and the orientation of individual lines |
| `orientation` | `False` | Rotate the whole image by 90°, 180°, or 270° |
| `reading_order` | `True` | [Restore reading order](https://github.com/Bodhi42/Occular-ocr/wiki/Layout-and-reading-order) |
| `tables` | `False` | [Recognize table structure](https://github.com/Bodhi42/Occular-ocr/wiki/Tables) |
| `languages` | `None` | Russian and English by default. Accepts a [list of codes](https://github.com/Bodhi42/Occular-ocr/wiki/Languages) or `"auto"` |
| `lm` | `True` | Use a language model for decoding when available for the language |
| `gpu` | `False` | [Run on a GPU](https://github.com/Bodhi42/Occular-ocr/wiki/Performance-and-GPU) using CUDA |
| `num_threads` | `None` | Threads per page. Defaults to the number of available logical CPUs, capped at eight |
| `recognizer` | `None` | Recognition model. Defaults to `svtr_lcnet`, with `svtr_t` as an alternative |
| `unwarp` | `False` | Flatten a curved page in an image |
| `detector` | `None` | Text detector. Defaults to `dbnet-onnx` |

If you pass a `Settings` object, the pipeline uses its values. For example, `OCRPipeline(Settings(tables=True, gpu=True))` enables tables and GPU processing.

With `tables=True`, table structure is available in `lines.tables` for images and `page["tables"]` for PDFs. Methods that return plain text format tables as Markdown.

## More features

- [Layout analysis](https://github.com/Bodhi42/Occular-ocr/wiki/Layout-and-reading-order) — `LayoutDetector`, `LayoutRegion`, `LayoutResult`, `LAYOUT_LABELS`.
- [Model management](https://github.com/Bodhi42/Occular-ocr/wiki/Models-and-offline-use) — `model_info()`, `WEIGHTS_DIR`, `download_layout()`, `layout_ready()`, `download_reading_order()`, `reading_order_ready()`.
- [Technical notes](https://github.com/Bodhi42/Occular-ocr/wiki/Technical-notes) — `TableRecognizer`, `get_optimal_workers()`, `Registry`.
