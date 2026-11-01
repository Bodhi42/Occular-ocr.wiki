# Performance, CPU workers and GPU

Start by separating first-run setup from steady-state processing. Model downloads, session creation, LM initialization and process-pool startup all affect a cold run.

## Reuse a pipeline

```python
from occular import OCRPipeline, Settings

pipeline = OCRPipeline(Settings(num_threads=4))
for filename in ["page1.png", "page2.png"]:
    lines = pipeline.process_image(filename)
    print(filename, len(lines))
```

Choose `svtr_lcnet` for the default lightweight recognizer. Try `recognizer="svtr_t"` on a labeled subset before paying its higher inference cost throughout a batch. A larger model is not a promise that every page improves.

## Threads and workers are different controls

| Control | Scope | Cost |
|---|---|---|
| `num_threads` in `Settings` | ONNX Runtime work within a page/model session | Too many threads can compete for cores |
| `workers` in `process_pdf()` / CLI | Parallel page tasks, using processes when safe | Each process loads models and consumes memory |

The default per-page thread setting is up to 8 available logical CPUs. Process workers divide the thread budget using estimated physical CPU availability. Automatic PDF workers also consider task count, estimated free memory and a ceiling of 16. Fewer than three OCR tasks default to sequential processing because worker startup can outweigh the benefit.

The worker memory estimate is roughly 1 GB each; this is a scheduling heuristic, not a hard upper bound or a promise that a machine can safely fit that many workers. Page dimensions, models, tables and decoding affect actual memory. Explicit `workers=N` can exceed the automatic cap and should be tested against available RAM.

```python
from occular import OCRPipeline, Settings

def main():
    pipeline = OCRPipeline(Settings(num_threads=4))
    pages = pipeline.process_pdf("batch.pdf", workers=2)
    print(len(pages))

if __name__ == "__main__":
    main()
```

Keep executable script work inside the `__main__` guard. Worker processes use spawn and import the main script again. When process execution is unavailable or considered unsafe, the library can use threads, capped at 8. Custom registered components and interactive environments can change this behavior. Use `workers=1` to isolate problems.

`get_optimal_workers()` is an older simple CPU-count helper, not the automatic memory-aware scheduler used by `process_pdf()`.

## Request CUDA

On a supported platform with an NVIDIA driver:

```bash
python -m pip install "occular-ocr[gpu]==0.5.1"
```

```python
from occular import OCRPipeline, Settings

pipeline = OCRPipeline(Settings(gpu=True))
lines = pipeline.process_image("page.png")
```

The same ONNX weights are used on CPU and CUDA. `gpu=True` is a request, not confirmation that CUDA initialized. The runtime warns and can continue on CPU if the provider or CUDA/cuDNN libraries are unavailable. Check logs and actual session providers when diagnosing fallback.

```python
import onnxruntime as ort

print(ort.get_available_providers())
```

This lists providers available to the installed runtime; it does not prove that a particular session successfully loaded CUDA. Occular's model initialization messages and runtime warnings provide additional evidence.

Avoid installing both `onnxruntime` and `onnxruntime-gpu` in the same environment: they provide the same Python module and can overwrite one another. Start with a clean environment if dependency packages conflict. The CUDA option is not an Apple Metal or generic AMD GPU switch.

For GPU PDF work, start with `workers=1` and monitor GPU memory. Multiple processes create multiple sessions; increasing process count does not automatically improve GPU throughput.

## A useful tuning order

1. Warm up on a representative page and reuse the pipeline.
2. Measure the default lightweight recognizer and a modest thread count.
3. For batches, compare one, two and four workers while monitoring RAM.
4. Evaluate disabling reading order only if top-to-bottom output is sufficient.
5. Evaluate `lm=False` only against actual transcription quality.
6. Enable tables, orientation and dewarp when the document task requires them.

Report both time per page and quality. A configuration that omits half a page is not a useful speed improvement.

## Implementation references

Published 0.5.1 source: [occular/parallel.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/parallel.py), [occular/_runtime.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/_runtime.py).
