# How OCR works

OCR has two distinct jobs: finding text on a page and reading the characters inside the detected regions. A good recognizer cannot recover a line that the detector never found.

## Image pipeline

```mermaid
flowchart TD
    A[Image file] --> B[Load as RGB]
    B --> C[Deskew: small page rotation]
    C --> D[Optional page orientation]
    D --> E[Optional UVDoc dewarp]
    E --> F[DBNet: find text lines]
    F --> G[SVTR: recognize line crops]
    G --> H[Decode: beam plus LM or greedy]
    H --> I[Optional layout-based reading order]
    I --> J[Optional table structure and text assignment]
    J --> K[Lines, plain text or table-aware text]
```

When guarded dewarping is enabled, OCR is run on both the original and dewarped candidates before choosing one. Line orientation handling is part of the deskew-enabled OCR path. These details are simplified in the diagram.

| Stage | What it answers | What it does not establish |
|---|---|---|
| Deskew/orientation/dewarp | Is the page easier to read after a geometric correction? | Whether the resulting text is correct |
| DBNet detection | Where are the text lines? | What those lines say |
| SVTR recognition | Which character sequences fit each crop? | A document's business meaning |
| Decoder and language model | Which sequence best balances model evidence and language context? | The validity of a name, date or account number |
| Layout detection | Which page regions resemble text, tables, pictures or other classes? | Structured field extraction or handwriting transcription |
| Reading order | In which sequence should the OCR lines be returned? | A perfect reconstruction of every complex layout |
| Table recognition | Which rows, columns and merged cells belong to a table? | Correct business values or formulas |

## Detection and recognition errors look different

If a line is absent from the detailed output, inspect the image quality and detection first. If a line box exists but its text is wrong, inspect the crop, language settings, recognizer choice and decoding.

If the words are correct but columns are mixed, investigate reading order. If the text is present but assigned to the wrong cell, investigate table boundaries and structure. Increasing confidence thresholds cannot solve every kind of error.

## PDF handling is a different entry point

A PDF can contain selectable text, scanned page images or both. In 0.5.1, `process_pdf()` first checks each page for nonempty text lines. If it finds any, it returns extracted text unless `force_ocr=True`. Otherwise, it renders the page and performs OCR.

The PDF OCR path runs deskew, recognition, reading order and optional tables. It does **not** run image-path page orientation or UVDoc in this release. Text extraction does not run OCR or layout-based reading-order correction. See [PDFs and coordinates](PDFs-and-coordinates) for the implications.

## What the library produces

The primary output is text with geometry. It does not automatically create a searchable PDF, an editable Word document, an Excel workbook or interactive PDF fields. You can build those workflows on top of the line and table output.

To select settings for your document, continue with [Preprocessing](Preprocessing), [Layout and reading order](Layout-and-reading-order) and [Tables](Tables).

## Implementation references

Published 0.5.1 source: [occular/pipeline.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/pipeline.py), [occular/recognizer_onnx.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/recognizer_onnx.py).
