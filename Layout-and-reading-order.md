# Layout analysis and reading order

Layout analysis finds larger page regions. Reading order uses those regions to arrange OCR lines. You can use region detection by itself without recognizing text.

## Detect page regions

```python
import json
from pathlib import Path
from occular import LayoutDetector

detector = LayoutDetector(score_threshold=0.6, num_threads=4)
layout = detector.detect("page.png")

print(layout.width, layout.height)
for region in layout.regions:
    print(region.label, region.score, region.bbox)

Path("layout.json").write_text(
    json.dumps(layout.to_dict(), ensure_ascii=False, indent=2),
    encoding="utf-8",
)
```

The model is D-FINE-S, executed through ONNX Runtime. `detect()` accepts a filename, a PIL image, or a NumPy image array. NumPy color input must be RGB; OpenCV's `imread()` returns BGR, so convert it first.

Each region has `bbox=(x1, y1, x2, y2)`, `score`, `label` and `label_id`. Coordinates are pixels of the exact input image. The returned `width` and `height` identify that coordinate frame. Regions are sorted by descending confidence, **not reading order**.

## Labels

| ID | Label | ID | Label |
|---|---|---|---|
| 1 | `Caption` | 10 | `Picture` |
| 2 | `Code` | 11 | `SectionHeader` |
| 3 | `Equation` | 12 | `Table` |
| 4 | `Figure` | 13 | `TableOfContents` |
| 5 | `Footnote` | 14 | `Text` |
| 6 | `Form` | 15 | `TextInlineMath` |
| 7 | `ListItem` | 16 | `stamp` |
| 8 | `PageFooter` | 17 | `signature` |
| 9 | `PageHeader` | 18 | `handwritten_text` |

Labels are predictions about region appearance. `Form` does not extract named fields or generate an interactive PDF form. `signature` does not verify a signature. `handwritten_text` does not switch on a dedicated handwriting recognizer. `Table` does not recover the cell grid; use [Tables](Tables) for that.

## Adjusting the threshold

```python
from occular import LayoutDetector

detector = LayoutDetector()
regions = detector.detect("page.png", score_threshold=0.75)
```

Raising the threshold retains fewer, more confident predictions. Lowering it may recover missed regions but can introduce false positives and overlapping duplicates. A threshold is not a guarantee of correct classification.

This threshold controls direct `LayoutDetector` calls. There is no `Settings(layout_threshold=...)` option in 0.5.1.

## Layout-based reading order

```python
from occular import ocr_detailed

lines = ocr_detailed("two-columns.png")  # reading_order=True by default
for line in lines:
    print(line.get("layout_label"), line.get("layout_region"), line["text"])

top_to_bottom = ocr_detailed("two-columns.png", reading_order=False)
```

The pipeline recognizes the whole page, detects layout on that same processed image, assigns lines to text regions with sufficient coverage, and orders regions and unassigned lines using a learned block-order model. Lines within a text region are ordered top to bottom. Lines are not discarded because they are outside a text region or overlap a `Picture` label.

`layout_region` refers to an index in the internally detected region list; `layout_label` records the matching class. Unassigned lines use `None`. The full internal region list is not embedded in each OCR result. A separate `detect()` call on the original image is not guaranteed to share its coordinate frame or indices if OCR preprocessing changed the image.

The reading-order stage reorders existing lines; it does not itself improve their character recognition. Complex layouts can still be ordered incorrectly. Compare the same page with `reading_order=False` to distinguish ordering problems from transcription problems.

PDF pages using existing-text extraction are sorted top to bottom in this release and bypass this OCR ordering stage. Use forced OCR if you want to evaluate the layout-based OCR path, understanding that recognition replaces text extraction.

## Model helpers

`download_layout()` and `download_reading_order()` both prepare the layout and block-order model files. `layout_ready()` and `reading_order_ready()` both check for these two files. A direct `LayoutDetector` only needs its detector weight, so those helpers can report false when the detector file exists but the block-order file is absent.

## Implementation references

Published 0.5.1 source: [occular/layout.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/layout.py), [occular/layout_order.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/layout_order.py), [occular/layout_order_model.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/layout_order_model.py).
