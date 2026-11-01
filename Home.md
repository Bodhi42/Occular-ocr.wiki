🌐 **English** · **[Переключиться на русский →](Home-RU)**

# Get text out of your documents

Occular-OCR is an all-in-one OCR toolkit built specifically for document processing.

Read scans and document photos into reusable text; recover page order and table cells when you need them.

[Install 0.5.1 and get the sample files](Getting-started#run-the-notebooks).

## Document → result

The notebook recognizes the whole synthetic receipt. To make the comparison readable, Matplotlib shows only its header, and `print()` selects the first four OCR lines:

![Selected receipt header, displayed by the actual Matplotlib cell](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/receipt-header.png)

```python
from occular import ocr

text = ocr("receipt.jpg")
print("FIRST FOUR LINES — full image recognized")
print("\n".join(text.splitlines()[:4]))
```

Actual selected text (the notebook also prints the excerpt label):

```text
СУПЕРМАРКЕТ «ВОЛГА-МАРКЕТ»
ул. Белинского, 32
00О «Волга-Ритейл»
ИНН 5260998741
```

The third line contains `00О` instead of `ООО`: OCR output needs review. [Run the complete image-to-text example](Getting-started#read-the-supplied-image), or open the receipt notebook below.

<details>
<summary>Open the real Jupyter run (all code visible)</summary>

![A Jupyter notebook with all code visible: Matplotlib displays the receipt and print displays the OCR text](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/jupyter-matplotlib-print.png)

</details>

[Download the notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Simple-OCR.ipynb) · [Receipt image](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/receipt.jpg)

## Try it

Run these commands in your **terminal**.

Install once:

```bash
python -m pip install "occular-ocr==0.5.1"
```

Read a document:

```bash
ocr scan.png
```

![A terminal running ocr scan.png and printing the recognized text](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/terminal-cli.png)

[Download the example scan](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/scan.png)

The text appears in your terminal. You can use `scan.pdf` instead. The first run downloads the models, so it takes longer.

**Using Python or Jupyter?** [Start with this three-line example →](Getting-started)

## What would you like to do?

- **Fix a tilted or sideways photo** → [Straighten the page](Preprocessing)
- **Read a page with two columns** → [Keep the right reading order](Layout-and-reading-order)
- **Get a table out of an invoice** → [Recognize tables](Tables)
- **Read a PDF with an old or broken text layer** → [Work with PDFs](PDFs-and-coordinates)
- **Read Ukrainian, Kazakh or another supported language** → [Choose a language](Languages)
- **Process a folder of scans** → [Use the command line](Command-line)

Something looks wrong? [Find your symptom here →](Troubleshooting)
