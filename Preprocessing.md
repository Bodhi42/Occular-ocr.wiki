# Straighten a difficult page

Is the whole page tilted, turned sideways, or curved? Pick the example that looks like your document.

## A tilted scan before and after correction

The notebook calls the deskew routine directly so you can see the corrected pixels. Normal OCR uses it automatically.

![Straighten a tilted scan: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-deskew.png)

[Download notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Deskew.ipynb) · [tilted.jpg](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/tilted.jpg)

## The scan leans a few degrees

**You usually don't need to do anything.** Small-angle correction, called *deskew*, is already on.

```python
from occular import ocr

text = ocr("tilted-scan.png")
```

## The photo is sideways or upside down

Turn on page orientation:

```python
from occular import ocr

text = ocr("sideways-photo.jpg", orientation=True)
```

## A sideways page turned upright

The displayed image is the model's actual correction. The cell prints its rotation and confidence.

![Turn a sideways page upright: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-orientation.png)

[Download notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Orientation.ipynb) · [sideways.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/sideways.png)



Occular tries to turn the page upright before reading it. If it isn't confident about the direction, it leaves the page as it is.

## The page curves near a book spine

Try dewarping. It attempts to flatten the page before reading:

```python
from occular import OCRPipeline, Settings

reader = OCRPipeline(Settings(unwarp=True))
text = reader.get_text("book-photo.jpg")
print(text)
```

This compares reading the original and flattened versions, then keeps the one with the better readability score. It takes longer and can still choose incorrectly.

**For PDFs:** in version 0.5.1, orientation and dewarping work through the image path. [Render PDF pages to images first →](Recipes#straighten-photographed-pages-inside-a-pdf)

<details>
<summary>More control: disable deskew or always dewarp</summary>

Use `ocr("scan.png", deskew=False)` to disable the default deskew handling. This also disables its per-line orientation handling.

`OCRPipeline(Settings(unwarp="always"))` skips the original-versus-flattened comparison. Use it only after checking that it helps your images; flat scans can get worse.

[Geometry and dewarping details →](Technical-notes#preprocessing)

</details>
