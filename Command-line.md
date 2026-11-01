# Command line

The installed command is `ocr`. `python -m occular` invokes the same CLI and helps ensure that you are using the intended Python environment.

## Common commands

```bash
# One image: text to stdout
ocr document.png

# One PDF: default text extraction, otherwise OCR
ocr document.pdf --dpi 300 --workers 2

# Ignore an existing PDF text layer
ocr document.pdf --force-ocr --workers 1

# One file: JSON with coordinates
ocr document.png --out result.json
ocr document.pdf --json > result.json

# Tables: Markdown in text output; structure in JSON
ocr invoice.png --tables
ocr invoice.png --tables --out invoice.json

# Files directly inside a folder: one .txt per file
ocr ./scans ./out --workers 2
```

PDF plain-text output includes `--- Page N ---` headers. For data interchange, use JSON instead of parsing the displayed text.

## Options in 0.5.1

| Option | Meaning |
|---|---|
| `--gpu` | Request CUDA execution |
| `--languages`, `--lang` | One code, comma-separated codes, or `auto` |
| `--dpi N` | PDF render resolution; default 300 |
| `--force-ocr` | OCR PDF pages even when they contain text |
| `--workers N` | Parallel workers for PDF/folder processing; automatic by default |
| `--out PATH`, `-o PATH` | Write JSON for one input file |
| `--json` | Print full JSON for one input file |
| `--orientation` | Enable image-path page orientation correction |
| `--tables` | Enable table processing |
| `--no-reading-order` | Return OCR lines top to bottom |
| `--model svtr_lcnet` / `--model svtr_t` | Select recognizer architecture |

```bash
ocr ukrainian.png --lang uk
ocr mixed.png --languages ru,kk
ocr document.png --model svtr_t
ocr document.png --no-reading-order
python -m occular --help
```

There are no public `--unwarp`, `--no-lm`, `--threads` or `--no-deskew` switches in this release. Use the Python API for those settings. Although `--orientation` is accepted for PDF input, the PDF OCR path does not apply it in 0.5.1; see [PDFs and coordinates](PDFs-and-coordinates).

## Folder behavior

Folder mode reads `.png`, `.jpg`, `.jpeg`, `.bmp`, `.tif`, `.tiff`, `.webp`, `.gif` and `.pdf` files directly in the input folder. It does not recurse. The image path loads one frame, so do not assume that an animated GIF or multipage TIFF is processed frame by frame.

Outputs are named `<input-stem>.txt`. Different extensions with the same stem collide, and existing output files can be overwritten. Use unique input stems or separate output directories.

`--out` and `--json` describe single-file output, not per-file batch JSON export. Batch processing prints progress and can skip failed files; check its final count and stderr. Use a Python loop if you need structured per-file error handling or JSON for a folder.

## JSON shapes

| Input | JSON shape |
|---|---|
| Image, tables off | List of line dictionaries |
| Image, `--tables` | `{"results": [...], "tables": [...]}` |
| PDF | List of page dictionaries, optionally containing `tables` |

Initialization messages go to stderr. When `--out` is used, stdout reports the saved filename; it is not the JSON document itself.

## Implementation references

Published 0.5.1 source: [occular/cli.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/cli.py).
