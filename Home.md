# Get text out of your documents

Occular-OCR is an all-in-one OCR toolkit built specifically for document processing.

## Document → result

Matplotlib displays the image; `print(text)` shows the recognized text.

![A Jupyter notebook with all code visible: Matplotlib displays the receipt and print displays the OCR text](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/jupyter-matplotlib-print.png)

[Download the notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Simple-OCR.ipynb) · [Receipt image](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/receipt.jpg)

## Try it

Run these commands in your **terminal**.

Install once:

```bash
pip install occular-ocr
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
