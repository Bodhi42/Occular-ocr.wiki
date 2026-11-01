# Preprocessing: skew, orientation and curvature

These features correct different geometric problems. Start with the default deskew and add the other features when the input needs them.

| Feature | Typical input problem | Default | Main tradeoff |
|---|---|---|---|
| `deskew=True` | A scan tilted by a few degrees; rotated line crops | On | Geometry can change; not a replacement for whole-page orientation |
| `orientation=True` | A whole document image is sideways or upside down | Off | Additional model; uncertain pages may remain unchanged |
| `unwarp=True` | Curved book pages or photographed paper | Off | Two OCR candidates are compared, so processing takes longer |
| `unwarp="always"` | You deliberately want every image dewarped | Off | Can harm flat pages; no readability comparison |

## Deskew

```python
from occular import ocr

text = ocr("scan.png")
unchanged_geometry_path = ocr("scan.png", deskew=False)
```

Page deskew estimates line directions with OpenCV and rotates only when enough detected segments agree and the angle lies between roughly 0.7° and 20°. It uses no neural weight file. The page canvas keeps its size and uses a white border, so content near edges can be affected.

The same setting also enables per-line crop orientation handling in the default detector path. Turning deskew off therefore changes more than the small page rotation. It can be useful when investigating geometry or comparing with an external preprocessing pipeline.

## Whole-page orientation

```python
from occular import ocr

text = ocr("sideways-photo.jpg", orientation=True)
```

The orientation model predicts a 0/90/180/270° page class. It applies a correction only when the predicted class is nonzero and confidence is at least 0.8. A sideways page can remain sideways if the model is uncertain. Sparse pages, scene photos and graphics are harder cases than document pages.

This operates before OCR on the image path. It is distinct from per-line orientation metadata, which does not record the full page preprocessing transform.

## UVDoc dewarping

```python
from occular import OCRPipeline, Settings

pipeline = OCRPipeline(Settings(unwarp=True))
lines = pipeline.process_image("curved-book-page.jpg")
```

UVDoc predicts a geometric warp. With `unwarp=True`, the pipeline recognizes the original and dewarped candidates and computes:

`readability = sum(len(line["text"]) * line["confidence"] for line in lines)`

The dewarped candidate wins only when its score is **more than 1.05 times** the original score. This is a heuristic, not a comparison against ground truth. More text and higher model confidence do not guarantee fewer transcription errors.

```python
from occular import OCRPipeline, Settings

always = OCRPipeline(Settings(unwarp="always"))
custom = OCRPipeline(Settings(unwarp="/path/to/uvdoc/model.onnx"))
```

`"always"` uses the default UVDoc model without comparing OCR candidates. Another string selects a local ONNX file, a folder containing `model.onnx`, or a Hugging Face model ID, with the guarded comparison. Model-download or initialization failures can still raise errors; the guarded path only falls back to the original candidate for failures inside the subsequent dewarp/candidate-OCR attempt.

There are no `unwarp_gate` or `unwarp_margin` settings in 0.5.1. Such options in older examples do not describe this release. `ocr()` does not accept `unwarp`; use `OCRPipeline`.

## Coordinates and PDF limits

Image boxes refer to the chosen processed image. Deskew, page rotation and UVDoc are not inverted back into original-image coordinates by the public result. For an exact overlay on an original image, use an externally controlled preprocessing workflow or disable transformations and compare results carefully.

The built-in PDF OCR path in 0.5.1 applies deskew, but does not apply the image-path `orientation` or `unwarp` steps. If you need those features, render the PDF pages to images and call `process_image()` on each. See [Recipes](Recipes) for an example.

## Implementation references

Published 0.5.1 source: [occular/pipeline.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/pipeline.py), [occular/deskew.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/deskew.py), [occular/orientation.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/orientation.py), [occular/unwarp_uvdoc.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/unwarp_uvdoc.py).
