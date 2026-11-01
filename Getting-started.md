# Getting started

## Install in an isolated environment

Use a Python version supported by the dependency wheels on your operating system. The package declares Python 3.8+, but this does not guarantee that every new Python/platform combination has all required wheels. Python 3.11 or 3.12 is a practical starting point.

```bash
python -m venv .venv
```

Activate it on Linux/macOS:

```bash
source .venv/bin/activate
```

Or in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the version documented here:

```bash
python -m pip install --upgrade pip
python -m pip install "occular-ocr==0.5.1"
python -c "import occular; print(occular.__version__)"
```

Model inference uses ONNX Runtime. You do not need PyTorch or a compiler for the normal installation. The optional native decoder is separate from the base package.

## Recognize one image

```python
from occular import ocr, ocr_detailed

print(ocr("document.png"))

lines = ocr_detailed("document.png")
for line in lines:
    print(line["text"], line["confidence"], line["quad"])
```

`ocr()` returns text. `ocr_detailed()` returns line dictionaries. Each `quad` contains four `[x, y]` points. They refer to the processed image, which can differ from the original after preprocessing. See [PDFs and coordinates](PDFs-and-coordinates).

## Recognize a PDF

```python
from occular import OCRPipeline

def main():
    pipeline = OCRPipeline()
    pages = pipeline.process_pdf("document.pdf", workers=1)
    for page in pages:
        print("Page", page["page"], "method:", page["method"])
        print("\n".join(line["text"] for line in page["results"]))

if __name__ == "__main__":
    main()
```

Start with `workers=1` to make setup and troubleshooting simple. Later, increase workers or leave them automatic. A PDF page with nonempty text is extracted rather than re-recognized by default. This also means that an old, incorrect OCR layer can be returned unchanged. Use `force_ocr=True` when you want image recognition instead.

## Recognize a folder

```bash
ocr ./scans ./out --workers 2
```

This creates one UTF-8 `.txt` file for each supported file directly inside `./scans`. It does not recursively traverse subfolders. Files sharing a stem, such as `scan.png` and `scan.pdf`, target the same output filename; rename them first or process them into separate folders.

## What happens on the first run?

The detector, recognizer and default layout/reading-order models are downloaded from Hugging Face if absent locally. The Russian language model is loaded when recognition actually needs it. Optional features can download additional models.

Allow the first run to finish before judging speed. Reuse one `OCRPipeline` across images to avoid rebuilding the pipeline for every file.

Next: [How OCR works](How-OCR-works), [Python API](Python-API), [Models and offline use](Models-and-offline-use).

## Implementation references

Published 0.5.1 source: [setup.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/setup.py), [occular/__init__.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/__init__.py), [occular/cli.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/cli.py).
