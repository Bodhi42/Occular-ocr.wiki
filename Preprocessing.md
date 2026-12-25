**English** · [Русский](Preprocessing-RU)

# Image preprocessing

Occular-OCR supports three geometric corrections. If you enable all three, the library applies them in the order shown before detecting text.

| Task | Method | Parameter | Default |
|---|---|---|---|
| Straighten a slightly tilted scan | FHT | `deskew` | On |
| Rotate a page by 90°, 180°, or 270° | OriNet | `orientation` | Off |
| Straighten curved lines | UVDoc | `unwarp` | Off |

## 1. Deskewing

If the sheet was tilted on the scanner, the text lines will slope. Occular-OCR uses the fast Hough transform (FHT) to estimate the overall skew and rotates the page to compensate.

![Top of a document before and after a 5.8° correction](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/deskew.png)

### Usage

Deskewing is on by default. Pass `deskew=False` to turn it off.

```python
from occular import ocr

text = ocr("tilted.jpg", deskew=True)
```

### Get the straightened image

`deskew_image()` returns the image and the correction angle in degrees. You can call it directly without running OCR.

```python
import numpy as np
from PIL import Image
from occular.deskew import deskew_image

image = np.array(Image.open("tilted.jpg").convert("RGB"))
corrected, angle = deskew_image(image)

print(angle)
Image.fromarray(corrected).save("corrected.png")
```

```text
5.8
```

[tilted.jpg](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/tilted.jpg) · [Jupyter Notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Deskew.ipynb)

## 2. Page orientation

OriNet estimates how far the page has rotated clockwise. The illustration shows the same document in all four orientations.

![Document in four orientations](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/orientation.png)

The library rotates the page in the opposite direction. If confidence falls below `0.8`, it leaves the image unchanged.

### Usage

```python
from occular import ocr

text = ocr("sideways.png", orientation=True)
```

### Get the orientation and corrected image

```python
import numpy as np
from PIL import Image
from occular.orientation import OrientationDetector

image = np.array(Image.open("sideways.png").convert("RGB"))
detector = OrientationDetector()
corrected, angle, score = detector.correct(image)

print(angle)
print(round(score, 3))
Image.fromarray(corrected).save("corrected.png")
```

```text
90
0.964
```

The page in `sideways.png` is rotated 90° clockwise. The library rotated it 90° counterclockwise to bring it upright.

[sideways.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/sideways.png) · [Jupyter Notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Orientation.ipynb)

## 3. Page unwarping

In photos of open books, lines often curve near the spine. UVDoc estimates the shape of the page and flattens it.

![Synthetic page before and after UVDoc processing](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/unwarp.png)

The right side shows the UVDoc result for `curved.png`. To use it directly for OCR, set `unwarp="always"`.

### Usage

```python
from occular import OCRPipeline, Settings

pipeline = OCRPipeline(Settings(unwarp=True))
lines = pipeline.process_image("curved.png")

for line in lines:
    print(line["text"])
```

### Modes

| Value | Behavior |
|---|---|
| `False` | Skip unwarping |
| `True` | Run OCR on both versions and compare results |
| `"always"` | Run OCR only on the flattened page |

With `unwarp=True`, the library runs OCR twice. For each version, it multiplies each line’s length by its recognition confidence and sums the products.

$$
S = \sum_{i=1}^{N} L_i \cdot C_i
$$

Here $N$ is the number of lines, $L_i$ is the character count of line $i$, and $C_i$ is its recognition confidence.

The library selects the flattened page only if its score exceeds the original by more than 5%.

For `curved.png` in Occular-OCR 0.5.2, the score rose from 419.58 to 429.98, about 2.5%. With `unwarp=True`, the library therefore kept the original page’s OCR result.

[curved.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/curved.png) · [Jupyter Notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Dewarp.ipynb)

## Combine corrections

```python
from occular import OCRPipeline, Settings

settings = Settings(
    deskew=True,
    orientation=True,
    unwarp=True,
)

pipeline = OCRPipeline(settings)
lines = pipeline.process_image("document.jpg")
```

## Practical considerations

- `deskew=False` also disables automatic orientation correction for individual lines.
- In 0.5.2, render PDF pages as images first to use `orientation` and `unwarp`.
- Text coordinates refer to the image after geometric correction.

[PDF processing](https://github.com/Bodhi42/Occular-ocr/wiki/PDFs-and-coordinates) · [Python API](https://github.com/Bodhi42/Occular-ocr/wiki/Python-API)
