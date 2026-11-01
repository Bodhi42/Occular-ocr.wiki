# Decoding, language models and confidence

The recognizer produces scores for character possibilities over a line crop. Decoding turns those scores into a text sequence.

## Greedy versus beam + language model

```python
from occular import ocr

with_context = ocr("document.png", lm=True)
greedy = ocr("document.png", lm=False)
```

Greedy decoding chooses the strongest character prediction at each step, collapses CTC repetitions and removes blank symbols. It avoids language-model loading and is useful as a fast baseline.

Beam search considers competing sequences. The default Russian decoder combines the visual evidence with an n-gram language model. It can resolve ambiguous letters and word boundaries, but language context can also prefer a plausible word over a rare name or unusual identifier. It does not check document facts.

The decoder includes code-preservation logic that draws code-like fragments from the greedy visual reading. This helps protect identifiers from language-model substitutions, but it is not a guarantee that every digit, code or name is correct. Validate important fields against your domain rules.

For additional Cyrillic languages, decoding is controlled by per-language configuration; see [Languages](Languages).

## What confidence means

```python
from occular import ocr_detailed

lines = ocr_detailed("document.png")
for line in lines:
    if line["confidence"] < 0.8:
        print("Review candidate:", line["text"])
```

The threshold here is an example for review prioritization, not an accuracy guarantee. Tune it on labeled examples from your own documents.

| Score | What it describes |
|---|---|
| OCR line `confidence` | Recognition evidence for a returned line |
| Layout region `score` | Detector confidence for a region/class prediction |
| Table `confidence` | Confidence that a detected box is a table |
| Extracted PDF line `confidence=1.0` | Placeholder for existing text extraction, not an OCR estimate |

The greedy recognizer uses a geometric mean of probabilities over nonblank emitting frames. The LM decoder uses a length-normalized acoustic score for its selected hypothesis, bounded above by 1. The code-preservation step can change returned fragments after that confidence calculation. Scores therefore are not calibrated probabilities that the final line is error-free.

A confidence of 0.95 does not establish that 95% of characters are correct, or that a line has only a 5% chance of error. Do not compare thresholds across greedy, LM, different languages or PDF text extraction without checking them on representative examples.

## Evaluate changes with ground truth

Keep a small set of documents with manually checked text. Compare character error rate, word error rate and exact matches for important fields. Also inspect missing lines: a high average score over detected lines can hide an entirely missed paragraph.

Change one option at a time: LM, recognizer architecture, language set or preprocessing. Keep the input image and model versions fixed so that the comparison answers a specific question.

## Optional native decoder

The repository includes an optional Rust decoder and platform wheels under `native/`. The normal package works with the Python decoder. A compatible installed native decoder is selected automatically; `OCCULAR_NATIVE_DECODER=0` disables that path for a comparison. Read the [native decoder README](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/native/README.md) for platform-specific installation instead of assuming that a wheel for another OS or architecture will work.

## Implementation references

Published 0.5.1 source: [occular/decoder_lm.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/decoder_lm.py), [occular/recognizer_onnx.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/recognizer_onnx.py), [occular/code_lock.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/code_lock.py).
