🌐 **English** · [Русский](Models-and-offline-use-RU)

# Where are the models?

[Install 0.5.1 and get the sample files](Getting-started#run-the-notebooks).

Prepare a machine for offline OCR by downloading the models before you disconnect. Occular downloads the files it needs on first use and reuses them later. Turning on tables or another language can trigger an additional download.

To see what is available on your machine:

```python
from occular import model_info

model_info()
```

This prints a report; it doesn't download missing files.

## Check the files on your machine

These checks inspect local layout/reading-order weights without downloading them:

```python
from occular import layout_ready, reading_order_ready, Settings

print("Layout weights available:", layout_ready())
print("Reading-order weights available:", reading_order_ready())
print("Default CPU threads:", Settings().resolved_threads())
```

Actual output on the example machine:

```text
Layout weights available: True
Reading-order weights available: True
Default CPU threads: 8
```

`True` means those required files were found, not that all optional models are installed or that inference succeeded. Run `model_info()` above to see the larger inventory. Paths, thread count and downloaded files differ by machine.

<details>
<summary>Open the real Jupyter run (all code visible)</summary>

![Check locally available models: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-model-status.png)

</details>

[Download notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Model-status.ipynb)


## Use Occular without internet

1. On a connected machine, run OCR with the settings and languages you will use.
2. Copy its model cache and any local model folders to the target machine.
3. Repeat your OCR test with networking unavailable before relying on it.

Test an actual scanned image. A PDF with selectable text might only exercise extraction and leave recognition models unprepared.

<details>
<summary>I need cache paths, environment variables or reproducible models</summary>

Models usually come from the Hugging Face cache. Package-local `occular/weights/` files can take precedence. `HF_HOME` selects a cache root; `HF_HUB_OFFLINE=1` disables Hub network requests.

Language models and UVDoc have separate lookup paths. Copying only the default detector and recognizer isn't enough for every optional feature.

[Model files, local overrides and version pinning →](Technical-notes#models-and-offline-use)

</details>
