# Troubleshooting

First record the installed version and reduce the failing case to one page with `workers=1`. Keep the original input so that a preprocessing change can be compared against it.

```bash
python -c "import occular; print(occular.__version__)"
python -m pip check
python -m occular --help
```

## Common symptoms

| Symptom | Likely explanation | Next check |
|---|---|---|
| Old or incomplete PDF text is returned | Any nonempty text lines select extraction, even if the scan body has more text | Inspect `page["method"]`; compare `force_ocr=True` |
| Confidence is 1.0 throughout a PDF | Existing text extraction uses a placeholder | Check `method`; do not use it as measured OCR confidence |
| PDF boxes are much too small or large | PDF points and render pixels are mixed | Use [coordinate units](PDFs-and-coordinates) for each page method |
| Boxes do not align with an original image | Deskew, orientation or dewarp changed geometry | Compare with transformations disabled or use a controlled preprocessing workflow |
| Columns are interleaved | Reading order is disabled, extraction bypassed OCR order, or layout ordering is wrong | Check `reading_order`, PDF method and direct layout predictions |
| A `Picture` region still contains OCR text | Layout labels do not exclude regions | Filter deliberately in your own application if required |
| `Form` is detected but fields are not extracted | Layout classes describe regions, not semantic key-value extraction | Add a field extraction layer on top of OCR geometry/text |
| A table box is present but cells are absent | Layout-only detection was used, or tables were not serialized | Enable `tables=True`; export `.tables` for images |
| Merged table headings look flattened | Markdown and CSV cannot encode spans | Read structured `cells` with `rowspan` and `colspan` |
| `orientation=True` or `unwarp=True` does not fix a PDF | Those stages are absent from the PDF OCR path in 0.5.1 | Use the rendered-image [recipe](Recipes) |
| `TypeError` for `unwarp_gate`, `workers` or `dpi` | Unsupported option or wrong entry point | Check [Python API](Python-API); use `process_pdf()` for PDF options |
| First run is slow or fails offline | Required model files are absent | Run `model_info()` and prepare the actual feature configuration online |
| `gpu=True` still uses CPU | Provider or CUDA libraries failed to initialize | Read stderr; check runtime packages and NVIDIA driver |
| More workers make processing slower or exhaust RAM | Pool startup, oversubscription or duplicated model memory | Start at 1, then compare 2 and 4 workers |
| A folder reports skipped files | Batch mode continues past processing failures | Read stderr and final success count; retry one file |
| Only one TIFF/GIF frame is returned | Image loading reads a single frame | Split a multipage image into separate files |
| `languages="ru,kk"` fails in Python | Comma-separated syntax belongs to CLI | Use `languages=["ru", "kk"]` |

## Inspect recognition separately from layout

```python
from occular import OCRPipeline, Settings

pipeline = OCRPipeline(Settings(
    deskew=False,
    orientation=False,
    unwarp=False,
    reading_order=False,
    tables=False,
    lm=False,
    num_threads=2,
))
lines = pipeline.process_image("problem-page.png")
for line in lines:
    print(line["quad"], line["text"], line["confidence"])
```

This is a diagnostic baseline, not the recommended quality configuration. Add options back one at a time. If text disappears, inspect detection. If text remains but changes, inspect recognition/decoding. If only sequence changes, inspect reading order.

## Environment conflicts

Use an isolated environment. `onnxruntime` and `onnxruntime-gpu` install the same module; multiple OpenCV distributions also share `cv2`. Mixing them can leave an environment inconsistent even when package names look reasonable. Reproduce in a fresh environment before repeatedly reinstalling individual dependencies.

The published package constrains PyMuPDF below 2.0 and has platform-specific OpenCV requirements. Do not force upgrades past those constraints while diagnosing the released configuration. If pip tries to compile a large dependency, check whether a compatible wheel exists for your Python, OS and CPU architecture.

## Reporting a useful issue

Include the package version, OS/architecture, Python version, installation command, minimal code/CLI invocation, exact traceback, relevant runtime/model warnings and whether the page used `text` or `ocr` processing. Describe expected versus observed text, ordering, boxes or table structure separately.

Attach a synthetic, public or appropriately redacted reproduction when possible. A description like “the table is wrong” is much easier to investigate with a small image, its returned cells and the expected row/column arrangement.

[Open an issue](https://github.com/Bodhi42/Occular-ocr/issues).

## Implementation references

Published 0.5.1 source: [occular/pipeline.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/pipeline.py), [occular/cli.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/cli.py), [setup.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/setup.py).
