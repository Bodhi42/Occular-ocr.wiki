# Why does OCR use a language model?

Some letters look alike, especially on blurry scans. A language model uses word patterns to help choose between possible readings.

**It's already on.** You don't need another setting for normal use.

## Try reading without language context

For unusual names or identifiers, it can be useful to compare:

```python
from occular import ocr

normal = ocr("scan.png")
without_context = ocr("scan.png", lm=False)
print(normal)
print(without_context)
```

Turning the language model off can be faster, but may introduce more spelling errors. Compare on your documents before choosing.

## What is confidence?

It is a score indicating how strongly recognition supports a line. It can help decide **what to review first**:

```python
from occular import ocr_detailed

for line in ocr_detailed("scan.png"):
    if line["confidence"] < 0.8:
        print("Check this:", line["text"])
```

Here, 0.8 is just an example threshold. A score of 0.95 does **not** mean that 95% of the characters are correct. Even a confident line can contain a wrong digit.

<details>
<summary>Why do all my PDF lines have confidence 1.0?</summary>

Existing PDF text is extracted, not recognized. Its score is a placeholder. Check whether the page's `method` is `"text"` before using confidence to prioritize review.

[Decoder details and score differences →](Technical-notes#confidence)

</details>
