🌐 **English** · [Русский](Getting-started-RU)

# Your first document

Turn a document image into text you can copy, search or save. An image returns a string; a PDF returns one string per page.

## Install

Run this in your project's Python environment. Matplotlib displays the sample image:

```bash
python -m pip install "occular-ocr==0.5.1" matplotlib
```

The first OCR call downloads model files and needs internet. Later calls reuse them. These pages describe release **0.5.1**; model files can change independently of the package, so see [offline reproducibility](Technical-notes#models-and-offline-use) for fixed deployments.

## Read the supplied image

Download [sample.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/sample.png) into your current working folder. In Python or Jupyter:

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 3))
plt.imshow(plt.imread("sample.png"))
plt.axis("off")
plt.show()
```

```python
from occular import ocr

text = ocr("sample.png")
print(text)
```

Actual returned text (model-loading messages omitted):

```text
INVOICE147
Paper:2packs
Total:200.00
```

The spaces missing from `INVOICE147` and `Paper:2packs` are actual OCR errors. Check important values against the image. Russian and English work by default.

<details>
<summary>Open the real Jupyter run (all code visible)</summary>

![Actual executed notebook with all code visible](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-quickstart.png)

</details>

[Quickstart notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Quickstart.ipynb)

## Save the text

```python
from pathlib import Path
from occular import ocr

Path("result.txt").write_text(ocr("sample.png"), encoding="utf-8")
```

This creates `result.txt` in the current folder. To read a PDF, [use the PDF example](PDFs-and-coordinates); it may extract existing text instead of recognizing the page image.

## Run the notebooks

Every feature page links its notebook and input. For the complete set:

1. Download [the examples ZIP](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Occular-OCR-examples.zip) and extract it into a folder.
2. In that folder, install the notebook dependencies and start Jupyter:

```bash
python -m pip install "occular-ocr==0.5.1" jupyterlab matplotlib
python -m jupyterlab
```

3. Open a notebook and run its cells in order. Keep each input file beside the notebook, using the filenames shown in the code. The ZIP includes a README and all inputs; `Simple-OCR.ipynb` uses `receipt.jpg`.

The package installs NumPy, Pillow and PyMuPDF used by the examples. The GPU notebook additionally needs [the GPU setup](Performance-and-GPU#have-an-nvidia-gpu). Standard Python scripts need Occular only; Matplotlib and Jupyter are for the illustrated examples. All code cells are visible, using ordinary Matplotlib and `print()`.

If installation fails, use a fresh Python 3.11 or 3.12 environment with compatible ONNX Runtime wheels. [Troubleshooting](Troubleshooting) covers import/model problems.

Next: [See what happens between image and text](How-OCR-works).
