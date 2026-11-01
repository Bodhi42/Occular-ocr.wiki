# Where are the models?

Occular downloads the model files it needs on first use and reuses them later. Turning on tables or another language can trigger an additional download.

To see what is available on your machine:

```python
from occular import model_info

model_info()
```

This prints a report; it doesn't download missing files.

## Check the files on your machine

The readiness checks return booleans. `model_info()` prints the model inventory. Paths and downloaded files will differ on your machine.

![Check locally available models: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-model-status.png)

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
