**English** · [Русский](Decoding-and-confidence-RU)

# Language model and recognition confidence

Occular OCR uses a language model by default (`lm=True`). When the recognizer proposes several readings of a line, the model helps choose one based on how frequently combinations of characters and words occur in the language.

With `lm=False`, the recognizer selects the most likely symbol at each step, collapses repeats, and removes blanks. Use this mode to skip loading the language model.

## Compare both modes on one receipt

Download [receipt-header-pao.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-header-pao.png) and run [compare.py](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/compare.py) from the same folder.

![Receipt header from ПАО «Волга-Ритейл»](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-header-pao.png)

```python
from occular import ocr_detailed

for mode in (True, False):
    print(f"lm={mode}")
    lines = ocr_detailed("receipt-header-pao.png", lm=mode)
    for line in lines:
        print(f"{line['confidence']:.3f}  {line['text']}")
```

Both modes produced identical text for all four lines, but their confidence scores (`confidence`) differ.

| Receipt line | lm=True | lm=False |
| --- | ---: | ---: |
| СУПЕРМАРКЕТ «ВОЛГА-МАРКЕТ» | 0.993 | 0.975 |
| ул. Белинского, 32 | 0.997 | 0.966 |
| ПАО «Волга-Ритейл» | 0.993 | 0.947 |
| ИНН 5260998741 | 0.968 | 0.921 |

Why does the same tax ID (ИНН) get two scores? With `lm=True`, the library normalizes the score of the selected reading by its length. With `lm=False`, it takes the geometric mean of the symbol probabilities at steps where the recognizer chose a nonblank symbol.

**Compare scores within the same mode.** To determine which mode is more accurate on your documents, compare the recognized text against a reference transcription.

## Which lines to review first

If you have time to check only two lines, sort by increasing `confidence` and take the first two.

```python
from occular import ocr_detailed

lines = ocr_detailed("receipt-header-pao.png")
for line in sorted(lines, key=lambda item: item["confidence"])[:2]:
    print(f"{line['confidence']:.3f}  {line['text']}")
```

The tax ID comes first. The score of 0.968 describes the recognizer’s confidence in the line. It cannot tell you what percentage of digits are correct.

To route lines for manual review automatically, choose a threshold using labeled documents. Count how many errors remain above the threshold and how many lines need manual review.

## PDF pages

Check each page’s `method` field. With `method="text"`, the library extracts text from the PDF and sets `confidence=1.0` as a placeholder. Exclude these pages when ranking lines by OCR confidence.

[More about text layers and scanned pages](https://github.com/Bodhi42/Occular-ocr/wiki/PDFs-and-coordinates)
