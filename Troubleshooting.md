🌐 **English** · [Русский](Troubleshooting-RU)

# Something looks wrong

[Install 0.5.1 and get the sample files](Getting-started#run-the-notebooks).

Find the symptom closest to yours. Change one thing at a time so you can see what helped.

## A PDF returns the same wrong text

It probably contains an old OCR layer. [Force fresh recognition →](PDFs-and-coordinates#the-pdf-already-has-text-but-its-wrong)

## Reproduce an incorrect PDF text layer

This synthetic PDF deliberately contains an incorrect hidden text layer. The page image says `INVOICE 147`, but extraction returns unrelated old text:

```python
from occular import OCRPipeline

reader = OCRPipeline()
existing = reader.get_text("old-ocr.pdf", workers=1)
fresh = reader.get_text("old-ocr.pdf", force_ocr=True, workers=1)
print("EXISTING TEXT LAYER")
print(existing[0])
print("\nFRESH OCR")
print(fresh[0])
```

Actual output:

```text
EXISTING TEXT LAYER
OLD INCORRECT TEXT LAYER

FRESH OCR
INVOICE147
Paper:2packs
Total:200.00
```

Fresh OCR reads the visible invoice and preserves its actual recognition errors (missing spaces). It returns data without modifying the PDF.

<details>
<summary>Open the real Jupyter run (all code visible)</summary>

![Read past an incorrect PDF text layer: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-fix-old-ocr.png)

</details>

[Download notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Fix-old-OCR.ipynb) · [old-ocr.pdf](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/old-ocr.pdf)


## Two columns are mixed together

Keep `reading_order=True`, which is the default. If this is a PDF, check whether you're extracting existing text rather than running OCR. [Reading order explained →](Layout-and-reading-order)

## A sideways photo is unreadable

Try `orientation=True`. For a tilted scan, deskew is already on. [See the three page corrections →](Preprocessing)

## A table becomes a pile of text

Use `tables=True`. If you need cells in your app, read `.tables` for an image or `page["tables"]` for a PDF. [Table example →](Tables)

## Some words or digits are wrong

Check that the image is sharp and the language is correct. Compare `lm=False` or the larger `recognizer="svtr_t"` on a few examples. Read important numbers back against the source image.

## A whole line is missing

The line may not have been detected. Inspect the original image for blur, very small text or poor contrast. With PDFs, also check for an incomplete existing text layer; forced OCR may help.

<details>
<summary>Boxes, confidence, speed or installation problems</summary>

- **Boxes don't line up:** preprocessing can move text; PDF extraction and OCR also use different units. [Coordinate details](Technical-notes#pdf-coordinates).
- **Every confidence is 1.0:** existing PDF text uses a placeholder score. [Confidence explained](Decoding-and-confidence).
- **Slow or out of memory:** try `workers=1`, then increase gradually. [Speed guide](Performance-and-GPU).
- **Missing models offline:** run your actual settings once online and copy the complete required cache. [Offline guide](Models-and-offline-use).
- **A setting is rejected:** check the [API page](Python-API); PDF options belong to `process_pdf()`.
- **Installation/import failure:** use a clean virtual environment and run `python -m pip check`. Avoid mixing CPU/GPU ONNX Runtime packages or multiple OpenCV distributions.

</details>

Still stuck? [Open an issue](https://github.com/Bodhi42/Occular-ocr/issues) with a small reproducible example, your command/code and the error message. A synthetic or redacted sample helps show what you expected.
