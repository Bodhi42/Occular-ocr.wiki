# Your first document

Install Occular-OCR in the Python environment you use for your project:

```bash
python -m pip install occular-ocr
```

## A small image, read in two cells

Matplotlib displays the input. The next cell calls `ocr()` and prints its text.

![Read your first image: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-quickstart.png)

[Download notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Quickstart.ipynb) · [sample.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/sample.png)


The pink lines in Jupyter are model-loading messages. The recognized text is printed below them.

## Read an image in Python

```python
from occular import ocr

text = ocr("sample.png")
print(text)
```

Replace `sample.png` with your file. You get a string containing the recognized text. Russian and English work by default.

## Save the text

```python
from pathlib import Path
from occular import ocr

Path("result.txt").write_text(ocr("sample.png"), encoding="utf-8")
```

That's enough for a normal scanned page. You don't need to choose models or tune settings to get started.

## Read a PDF

```python
from occular import ocr

pages = ocr("document.pdf")
for number, text in enumerate(pages, start=1):
    print(f"Page {number}:")
    print(text)
```

A PDF returns a **list of strings**, one per page. [More about PDFs →](PDFs-and-coordinates)

<details>
<summary>First run or installation taking a while?</summary>

The first OCR run downloads model files. Later runs reuse them. You need internet access for that first download.

If installation fails, try a fresh virtual environment with Python 3.11 or 3.12. The package needs compatible ONNX Runtime wheels for your OS and Python version.

[Installation and model problems →](Troubleshooting)

</details>

Next: [See what the main features do →](How-OCR-works)

[Download notebooks and input files](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Occular-OCR-examples.zip).
