🌐 **English** · [Русский](Performance-and-GPU-RU)

# Make a batch run faster

[Install 0.5.1 and get the sample files](Getting-started#run-the-notebooks).

Start by processing a few representative pages. The first run includes model setup, so measure later runs too.

## Reuse the reader

If your app handles many images, create the pipeline once:

```python
from occular import OCRPipeline

reader = OCRPipeline()
for filename in ["page1.png", "page2.png"]:
    print(reader.get_text(filename))
```

## Measure a warmed-up page

This measures a second call after an explicit warm-up, using the supplied receipt:

```python
from time import perf_counter
from occular import OCRPipeline

reader = OCRPipeline()
reader.get_text("receipt.jpg")  # warm up the models

started = perf_counter()
text = reader.get_text("receipt.jpg")
seconds = perf_counter() - started
print("Seconds for this page:", round(seconds, 2))
print("Recognized lines:", len(text.splitlines()))
```

Actual output from one CPU run:

```text
Seconds for this page: 12.23
Recognized lines: 43
```

This is a reproducible measurement method, not a speed promise or a comparison with GPU. Your timing depends on document, hardware and cached models.

<details>
<summary>Open the real Jupyter run (all code visible)</summary>

![Reuse a pipeline and measure a page: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-timing.png)

</details>

[Download notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Timing.ipynb) · [receipt.jpg](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt.jpg)



## Read PDF pages in parallel

```bash
ocr document.pdf --workers 2
```

Try 1, 2 and 4 workers. More workers need more memory, so a higher number can make things worse. [Using workers from Python →](Technical-notes#workers)

## Have an NVIDIA GPU?

Install the CUDA dependencies:

```bash
python -m pip install "occular-ocr[gpu]==0.5.1"
```

Then request GPU execution:

```python
from occular import ocr

text = ocr("scan.png", gpu=True)
```

## Check what actually runs on CUDA

Use a GPU-enabled environment for this complete check:

```python
import onnxruntime as ort

print("Installed runtime providers:")
print(ort.get_available_providers())
```

```python
from occular import ocr

text = ocr("receipt.jpg", gpu=True)
print("\n".join(text.splitlines()[:5]))
```

Selected actual startup messages from the shown run:

```text
Loaded DBNet detector (GPU/CUDA, threads=8)
Loaded SVTR recognizer (vocab=185 chars, GPU/CUDA, threads=8)
```

Both detector and recognizer reported `GPU/CUDA`. The provider list alone cannot confirm that sessions initialized on CUDA. On another machine, CPU fallback may be reported.

<details>
<summary>Open the real Jupyter run (all code visible)</summary>

![Request CUDA execution: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-gpu.png)

</details>

[Download notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/GPU.ipynb) · [receipt.jpg](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt.jpg)



You need a compatible NVIDIA driver and platform. Read the startup messages: if CUDA can't load, Occular can fall back to CPU.

<details>
<summary>What else can I tune?</summary>

- `num_threads` controls work within a page; `workers` controls parallel tasks.
- The default recognizer is the lightweight `svtr_lcnet`. Try `recognizer="svtr_t"` when comparing accuracy, with a higher inference cost.
- `reading_order=False` skips layout ordering if your app doesn't need it.
- `lm=False` skips language-model decoding. Check quality before keeping it off.
- For GPU PDF processing, start with one worker and monitor GPU memory.

[Worker, thread and runtime details →](Technical-notes#workers)

</details>
