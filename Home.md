**English** · [Русский](Home-RU)

# Occular-OCR

Occular-OCR is a Python library for reading text from scans, photos, and PDFs. It recognizes Russian and English by default. You can also retrieve line coordinates, reading order, and table structure.

## From receipt to text

![Receipt header](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-header-pao.png)

Download the [receipt](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-pao.png) and print the first four lines.

```python
from occular import ocr

text = ocr("receipt-pao.png")
print("\n".join(text.splitlines()[:4]))
```

```text
СУПЕРМАРКЕТ «ВОЛГА-МАРКЕТ»
ул. Белинского, 32
ПАО «Волга-Ритейл»
ИНН 5260998741
```

## Where to start

[Quick start](Getting-started) · [How Occular-OCR works](How-OCR-works) · [Python API](Python-API)

| Task | Guide |
|---|---|
| Rotate a photo or straighten a scan | [Preprocessing](Preprocessing) |
| Read a page with multiple columns | [Reading order](Layout-and-reading-order) |
| Extract rows, columns, and cells | [Tables](Tables) |
| Process a PDF and draw boxes around text | [PDFs and coordinates](PDFs-and-coordinates) |
| Choose a recognition language | [Languages](Languages) |
| Run the library offline | [Models and offline use](Models-and-offline-use) |
| Save results as JSON, CSV, or TXT | [Recipes](Recipes) |
| Diagnose a problem | [Troubleshooting](Troubleshooting) |
