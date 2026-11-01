# Make a batch run faster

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

The warm-up call is visible. The following call is timed with `perf_counter()`. Your timing depends on the document and hardware.

![Reuse a pipeline and measure a page: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-timing.png)

[Download notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Timing.ipynb) · [receipt.jpg](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt.jpg)



## Read PDF pages in parallel

```bash
ocr document.pdf --workers 2
```

Try 1, 2 and 4 workers. More workers need more memory, so a higher number can make things worse. [Using workers from Python →](Technical-notes#workers)

## Have an NVIDIA GPU?

Install the CUDA dependencies:

```bash
pip install "occular-ocr[gpu]"
```

Then request GPU execution:

```python
from occular import ocr

text = ocr("scan.png", gpu=True)
```

## Check what actually runs on CUDA

In this run, both model startup messages report `GPU/CUDA`. The installed-provider list alone does not confirm that CUDA initialized.

![Request CUDA execution: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-gpu.png)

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
