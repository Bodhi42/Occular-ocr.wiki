**English** · [Русский](How-OCR-works-RU)

# How Occular-OCR works

Follow the line `ПАО «Волга-Ритейл»` from a [receipt photo](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-pao.png) to the recognized text.

```mermaid
flowchart TD
    A[Document image] --> B[Preprocessing]
    B --> C[Text detection · DBNet]
    C --> D[Text recognition · SVTR]
    D --> E[Decoding · CTC and language model]
    E --> F[Reading order]
    F --> G[Text and line coordinates]
```

## Preprocessing

The library straightens slightly tilted scans. For rotated photos, enable page orientation detection. For curved pages, enable unwarping. [See preprocessing examples](Preprocessing).

## Text detection

DBNet finds lines of text in the image. Four points in pixel coordinates define each detected region.

![Detection boxes around four lines on the receipt](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/receipt-lines-pao.png)

## Recognition and decoding

The library crops each region and passes it to the SVTR recognizer. At each position along the line, the model estimates which characters it sees.

The CTC decoder turns these estimates into a character sequence. A single letter can span several positions, so the decoder collapses consecutive repeats and removes blank symbols. A [language model](Decoding-and-confidence) helps choose among possible readings.

## Reading order

On a receipt, you read from top to bottom. On a two-column page, you typically finish one column before moving to the next. The library identifies [page regions and their reading order](Layout-and-reading-order) to reconstruct that sequence.

## Inspect a single line

Call `ocr_detailed()` and select the third line of the receipt. This example disables deskewing so the coordinates match the original image.

```python
from occular import ocr_detailed

lines = ocr_detailed("receipt-pao.png", deskew=False)
line = lines[2]
print(line["text"])
print(round(line["confidence"], 4))
print([[round(x), round(y)] for x, y in line["quad"]])
```

```text
ПАО «Волга-Ритейл»
0.9976
[[391, 391], [690, 391], [690, 443], [391, 443]]
```

| Field | Meaning |
|---|---|
| `text` | Recognized line |
| `confidence` | Recognition confidence from 0 to 1 |
| `quad` | Coordinates of the four corners of the text region |

[Preprocessing](Preprocessing) · [Python API](Python-API)
