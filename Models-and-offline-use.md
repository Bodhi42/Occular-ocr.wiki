# Models, downloads and offline use

The Python package and model files are separate. Installing the package does not mean that every model is already available without a network connection.

```python
from occular import model_info, WEIGHTS_DIR

print(WEIGHTS_DIR)
model_info()
```

`model_info()` prints status; it does not download missing files. Its catalog is useful but is not a complete verification of every optional feature or every language-specific dependency. A real smoke run for your chosen configuration is the best offline readiness check.

## What gets loaded

| Feature | Main files/location |
|---|---|
| Text detection | `detector_dbnet_fp32.onnx` |
| Default ru/en recognition | `recognizer_svtr_lcnet_fp32.onnx`, `recognizer_charset.txt` |
| Larger ru/en recognition | `recognizer_svtr_fp32.onnx`, same charset |
| Additional Cyrillic recognition | Architecture-specific `*_cyr12_fp32.onnx` and `recognizer_charset_cyr12.txt` |
| Default reading order | `layout_dfine_s144k_fp32.onnx`, `layout_order_blocks_fp32.onnx` |
| Page orientation | `orientation_orinet_fp32.onnx` |
| Automatic language routing | `langid_models.pkl` |
| Tables | `table_detect_dfine_v4_fp32.onnx`, `table_struct_v4_main_fp32.onnx`, `table_struct_v4_merge_fp32.onnx` |
| Russian LM | `compact_lm.npz`, `unigrams.txt` from `Shivin11/occular-lm-ru` |
| Additional-language LMs | Per-language files from `Shivin11/occular-lm-cyr`, where configured |
| UVDoc | `model.onnx` from `Shivin11/occular-uvdoc` by default, or your configured model path |

Standard detector, recognizer, layout and table weights come from `Shivin11/occular-ocr`. Main model files are first looked up under package-local `occular/weights/`; if absent there, the loader uses Hugging Face download/cache handling. The LM and UVDoc have separate resolution paths.

## Prepare an offline machine

On an internet-connected machine with the same intended package/model configuration:

1. Install the package and runtime dependencies. Save compatible package wheels separately if installation must also happen offline.
2. Set a dedicated `HF_HOME` if you want a self-contained model cache.
3. Run representative **image OCR**, not only a PDF with selectable text, to trigger recognizer and LM loading.
4. Exercise each optional feature, language set and recognizer architecture you will need.
5. Copy the complete cache, preserving its directory structure and symlinks or materializing their targets. Include separately configured local models/LM directories.
6. Test the final machine with Hugging Face offline mode before relying on it.

Example environment variables on Linux/macOS:

```bash
export HF_HOME=/path/to/occular-hf-cache
# Run your actual OCR configuration here while online.

export HF_HUB_OFFLINE=1
# Repeat the same representative OCR run without network downloads.
```

Set these variables before starting Python and importing the relevant libraries. On Windows, use the equivalent PowerShell environment assignments.

Pre-download layout models explicitly if useful:

```python
from occular import download_layout, layout_ready

print(download_layout())
print(layout_ready())
```

This prepares the layout and block-order models only; it does not prepare OCR, language models, tables or UVDoc.

## Local overrides and reproducibility

| Variable | Use |
|---|---|
| `HF_HOME` | Hugging Face cache root |
| `OCCULAR_LM_DIR` | Russian LM folder containing `compact_lm.npz` and `unigrams.txt` |
| `OCCULAR_CYR_LM_DIR` | Folder containing `<language>/compact_lm.npz` and `<language>/unigrams.txt` |
| `OCCULAR_WEIGHTS_REVISION` | Hub revision passed by the main weight loader; local weight files still take precedence |
| `OCCULAR_NATIVE_DECODER=0` | Disable automatic native decoder selection |

The package defaults to an unpinned Hub revision for main weights. Pinning the Python package alone does not freeze every downloaded model. Record package versions, the actual model artifacts/revisions and local override paths when reproducing an experiment.

`OCCULAR_WEIGHTS_REVISION` is not a global revision pin for every Hub repository: Russian LM and UVDoc use separate resolution, while additional-language LM downloads reuse this revision value. A commit SHA from the main weights repository is not generally valid in the separate Cyrillic LM repository. For strict offline reproducibility, retain the exact files and configure local LM/model paths rather than assuming one revision freezes all artifacts.

Source code and model weights have separate terms. Consult [WEIGHTS_LICENSE.md](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/WEIGHTS_LICENSE.md), [LICENSE](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/LICENSE) and the terms for separately supplied models and dependencies.

## Implementation references

Published 0.5.1 source: [occular/model_files.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/model_files.py), [occular/decoder_lm.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/decoder_lm.py), [occular/unwarp_uvdoc.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/unwarp_uvdoc.py).
