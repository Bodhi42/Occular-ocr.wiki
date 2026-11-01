# Occular-OCR user guide

Occular-OCR turns document images and PDFs into text, line coordinates and, optionally, structured tables. It is designed around Russian/English OCR and also supports twelve additional Cyrillic-script languages.

This guide explains **what each feature changes, when to use it, how to read its output and what to check when the result looks wrong**.

**Documented version: 0.5.1**, published source commit [`5dbd162`](https://github.com/Bodhi42/Occular-ocr/tree/5dbd162a45ee562648d208df8cd62318ffdecffd). Examples and defaults refer to that version. Occular Reader is a separate application; its UI and local engine experiments are outside this guide.

## Start here

```bash
python -m pip install "occular-ocr==0.5.1"
ocr document.png
```

```python
from occular import ocr

text = ocr("document.png")
print(text)
```

The first run downloads the models it needs. See [Getting started](Getting-started) for setup and [Models and offline use](Models-and-offline-use) for preparing a machine without internet access.

## Find the explanation you need

| Your task or question | Read |
|---|---|
| Understand detection, recognition and the processing stages | [How OCR works](How-OCR-works) |
| Call the library and understand its return values | [Python API](Python-API) |
| Process a file or a folder from a terminal | [Command line](Command-line) |
| Correct a skewed, sideways or curved document | [Preprocessing](Preprocessing) |
| Read columns in the right order or locate page regions | [Layout and reading order](Layout-and-reading-order) |
| Recover a table's cells, rows and merged cells | [Tables](Tables) |
| Handle an existing PDF text layer and interpret coordinates | [PDFs and coordinates](PDFs-and-coordinates) |
| Recognize Ukrainian, Kazakh or a mixture of languages | [Languages](Languages) |
| Understand the language model and confidence scores | [Decoding and confidence](Decoding-and-confidence) |
| Tune CPU workers, memory or CUDA | [Performance and GPU](Performance-and-GPU) |
| Find downloaded weights or prepare offline processing | [Models and offline use](Models-and-offline-use) |
| Copy a complete script for a common workflow | [Recipes](Recipes) |
| Diagnose missing text, unexpected boxes or installation problems | [Troubleshooting](Troubleshooting) |

## Defaults at a glance

| Feature | Default in 0.5.1 | Effect |
|---|---|---|
| Text recognition | `svtr_lcnet`, Russian/English | Reads the detected lines |
| Deskew | On | Corrects small page skew and enables per-line orientation handling |
| Page orientation | Off | Optional correction of 90°, 180° and 270° page rotations for images |
| Dewarping | Off | Optional UVDoc correction of curved image pages |
| Language model | On | Uses beam search with language context |
| Reading order | On | Uses layout regions and a block-order model to reorder OCR lines |
| Tables | Off | Optional table structure and assignment of text to cells |
| GPU | Off | CPU execution; CUDA can be requested |
| PDF with existing text | Extract text | OCR is used only when no nonempty text lines are found, unless forced |

The PDF text path and OCR path differ. In particular, extraction does not use OCR confidence, and the PDF OCR path in 0.5.1 does not run page orientation or UVDoc. See the feature pages before relying on these settings for PDFs.

## Project links

- [Source and README](https://github.com/Bodhi42/Occular-ocr)
- [Changelog](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/CHANGELOG.md)
- [Report a problem](https://github.com/Bodhi42/Occular-ocr/issues)
- [Source license](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/LICENSE) and [model weight terms](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/WEIGHTS_LICENSE.md) are separate; third-party dependencies have their own terms.
