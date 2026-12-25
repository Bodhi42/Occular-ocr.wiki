**English** · [Русский](Technical-notes-RU)

# Technical notes

A reference for integrating Occular OCR 0.5.2 into your application.

| Task | What to check |
|---|---|
| Rotate a scan inside a PDF | Save the page as an image and pass its path to `process_image()`. `process_pdf()` skips `orientation` and `unwarp` even with `force_ocr=True`. |
| Pass a color NumPy array | `LayoutDetector` expects RGB and `TableRecognizer` expects BGR. |
| Draw boxes on a document | Check the coordinate units and whether processing changed the page geometry. |
| Distribute pages across processes | `workers` sets the number of workers and `num_threads` controls threads within the model. |

## Preprocessing

`process_image()` applies enabled operations in the following order.

1. **Deskewing** (`deskew=True` by default). The library estimates skew from lines and corrects angles between 0.7° and 20° when the estimates agree closely enough. Rotation keeps the canvas size fixed, so text near the edges may fall outside it. This option also controls orientation correction for individual lines.
2. **Page rotation** (`orientation=True`). The model chooses a multiple of 90°. Below 0.8 confidence, the page stays in its original orientation.
3. **Page unwarping** (`unwarp=True`). The library runs OCR before and after UVDoc flattens the page. It sums `len(text) * confidence` across lines for each version.

If the original score is 100, the flattened page must score **above 105** to replace it. At exactly 105, the original wins. With `unwarp="always"`, the library reads only the flattened page and skips the comparison.

## PDF coordinates

Check `method` on **each page**. A single PDF can use both methods.

| Result | Coordinate units for lines and tables |
|---|---|
| `method="text"` | PDF points. One point equals 1/72 inch. |
| `method="ocr"` | Pixels in the rendered page, after deskewing if enabled. |
| `process_image()` | Pixels in the preprocessed image. |

At 144 DPI, PDF point (100, 50) maps to pixel (200, 100) on an unrotated, uncropped image. The formula `pixels = points * dpi / 72` accounts only for scaling. If preprocessing changed the page geometry, you need the inverse transformation to overlay boxes on the original. The API does not return the full set of transformations.

A page number alone in the text layer can trigger `method="text"`. Pass `force_ocr=True` to read the scanned image. PDF OCR supports `deskew`.

[PDF coordinate examples](https://github.com/Bodhi42/Occular-ocr/wiki/PDFs-and-coordinates)

## Layout

`LayoutDetector.detect()` accepts a file path, PIL image, or NumPy array. If you loaded a color image with `cv2.imread()`, convert it with `cv2.cvtColor(image, cv2.COLOR_BGR2RGB)` before calling the detector.

`result.regions` lists regions in descending order of `score`. Each region provides `bbox=(x1, y1, x2, y2)` in input image pixels, `label`, and `label_id`. The default `score_threshold` is 0.6. A threshold passed to `detect()` applies only to that call.

| Content type | Label values |
|---|---|
| Text and headings | `Text`, `SectionHeader`, `Caption`, `Footnote` |
| Page structure | `PageHeader`, `PageFooter`, `ListItem`, `TableOfContents` |
| Illustrations, forms, and tables | `Figure`, `Picture`, `Form`, `Table` |
| Code and equations | `Code`, `Equation`, `TextInlineMath` |
| Stamps, signatures, and handwriting | `stamp`, `signature`, `handwritten_text` |

A label describes the region’s contents. For example, `signature` locates a signature. The detector cannot verify its authenticity.

To determine reading order, the library matches lines to regions by overlap. Unmatched lines remain in the output. A line’s `layout_region` index refers to the region list for that run. Calling `detect()` separately may produce different indices.

## Tables

The `Table` layout label locates a table. Enable `tables=True` in `OCRPipeline` to retrieve rows, columns, and cell text.

| Call | Return value |
|---|---|
| `reader.detect(image)` | Boxes `(x1, y1, x2, y2, confidence)` in page pixels |
| `reader.structure(crop)` | Row and column boundaries relative to the crop, plus merged cell information |
| `OCRPipeline` with `tables=True` | A four-coordinate `bbox`, separate `confidence` field, grid dimensions, and cells with text for each table |

Here `reader` is a `TableRecognizer` instance. Both low-level calls accept BGR. The OCR pipeline adds text to cells. Row `r` and column `c` indices start at zero. A cell with `r=0`, `c=1`, and `colspan=2` spans the second and third columns of the first row. Use JSON to preserve merges.

## Confidence

For an OCR line, `confidence` measures text recognition confidence. For a table, it measures detection confidence. A layout region’s `score` comes from the layout detector. Choose a separate threshold for each metric.

Lines extracted from a PDF text layer always receive `confidence=1.0` regardless of content. Use a single decoding mode when comparing OCR lines.

[How confidence works with and without a language model](https://github.com/Bodhi42/Occular-ocr/wiki/Decoding-and-confidence)

## Workers

With `workers=None`, the library counts the PDF pages that require OCR. It processes fewer than three such pages sequentially. Otherwise, it chooses up to 16 workers based on the task count, available CPUs, and estimated free memory.

For example, if only two pages of a 50-page PDF require OCR, automatic mode processes them one at a time. With `force_ocr=True`, all 50 pages count.

To start separate processes, put the call to `process_pdf()` under `if __name__ == "__main__":`. The library may use threads if it cannot start processes or if you select a third-party component from the registry.

## Version and registered components

The [inspect_ocr.py](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/inspect_ocr.py) script prints the package version and the components registered in `Registry`. You can run it without downloading model weights.

```python
from importlib.metadata import version
from occular import Registry, get_optimal_workers

print("Occular OCR", version("occular-ocr"))
print("Detectors", Registry.list_detectors())
print("Recognizers", Registry.list_recognizers())
print("Workers", get_optimal_workers())
```

```text
Occular OCR 0.5.2
Detectors ['dbnet-onnx']
Recognizers ['crnn-onnx', 'multilingual']
Workers 4
```

The downloadable script prints the same labels in Russian. The last number depends on your computer. `get_optimal_workers()` uses the CPU count and defaults to a maximum of four. `process_pdf(workers=None)` chooses its worker count independently.

[Prepare models for offline use](https://github.com/Bodhi42/Occular-ocr/wiki/Models-and-offline-use) · [Python API](https://github.com/Bodhi42/Occular-ocr/wiki/Python-API)
