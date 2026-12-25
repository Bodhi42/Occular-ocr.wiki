**English** · [Русский](Getting-started-RU)

# Quick start

Install Occular-OCR, read a receipt header, and save the text to a file. Then process a PDF one page at a time.

## Installation

```bash
pip install occular-ocr
```

The library downloads the models on first use. For offline use, [download them in advance](Models-and-offline-use).

## Read the sample image

Download [receipt-header-pao.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-header-pao.png) to the directory where you run Python.

![Receipt header](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-header-pao.png)

```python
from occular import ocr

text = ocr("receipt-header-pao.png")
print(text)
```

```text
СУПЕРМАРКЕТ «ВОЛГА-МАРКЕТ»
ул. Белинского, 32
ПАО «Волга-Ритейл»
ИНН 5260998741
```

## Save the text

Add these two lines to the end of your script.

```python
from pathlib import Path

Path("result.txt").write_text(text, encoding="utf-8")
```

## Read a PDF

Download the [sample contract](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/scan.pdf) and save it as `document.pdf`. For PDFs, `ocr()` returns a list of strings, one per page.

```python
from occular import ocr

pages = ocr("document.pdf")
for number, page in enumerate(pages, start=1):
    print(f"Page {number}")
    print(page)
```

By default, the library extracts any existing PDF text layer. [Learn how to force OCR and retrieve line coordinates](PDFs-and-coordinates).

## Run from the terminal

```bash
ocr receipt-header-pao.png
```

[More CLI commands](Command-line)

## Run the notebooks

Download the [examples archive](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Occular-OCR-examples.zip), extract it, and open the folder in Jupyter. Keep the documents in the same directory as the notebooks.

[How Occular-OCR works](How-OCR-works) · [Python API](Python-API) · [Recipes](Recipes)
