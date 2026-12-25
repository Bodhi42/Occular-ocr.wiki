**English** · [Русский](Models-and-offline-use-RU)

# Models and offline use

To run OCR on an isolated network, download the models on a computer with access to Hugging Face and transfer them with the library. This example sets up Occular OCR 0.5.2 on Linux and tests offline recognition on a Russian receipt.

## 1. Download the models

Save [prepare_models.py](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/prepare_models.py), [check_offline.py](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/check_offline.py), and [receipt-header-pao.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-header-pao.png) in the same folder. Open that folder in a terminal and run these commands in a virtual environment.

```bash
python -m pip install "occular-ocr==0.5.2"
python prepare_models.py
```

The script creates an `occular-models` folder. The seven files take up about 459 MiB.

| Component | Purpose | Size |
| --- | --- | ---: |
| DBNet detector | Finds text on the page | 96 MiB |
| SVTR recognizer and character set | Reads detected lines | 29 MiB |
| Two layout models | Identify blocks and determine reading order | 53 MiB |
| Russian language model and dictionary | Help select a reading for each line | 280 MiB |

Tables, orientation correction, unwarping, and additional languages require other models. Test any features you need on your own documents before transferring the files.

## 2. Transfer the files

If the target computer already has the same version of Occular OCR, transfer just the `occular-models` folder, test script, and receipt. Use an archive to preserve symbolic links in the Hugging Face cache.

```bash
tar -czf offline.tar.gz occular-models check_offline.py receipt-header-pao.png
```

If you also need to install the library offline, download packages on a computer with the same OS, architecture, and Python version as the target.

```bash
python -m pip download --only-binary=:all: -d wheels "occular-ocr==0.5.2"
```

Transfer the archive and `wheels` folder to the isolated network. Extract the archive with `tar -xzf offline.tar.gz`. Run the following command in the target virtual environment to install the local packages.

```bash
python -m pip install --no-index --find-links=wheels "occular-ocr==0.5.2"
```

## 3. Test recognition

Run `python check_offline.py` on the offline computer. The script checks for reading order models and reads this receipt header.

![Receipt header from ПАО «Волга-Ритейл»](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-header-pao.png)

```text
reading_order_ready: True
СУПЕРМАРКЕТ «ВОЛГА-МАРКЕТ»
ул. Белинского, 32
ПАО «Волга-Ритейл»
ИНН 5260998741
```

## Use the models in your application

Set the paths **before importing** `occular`. Replace `/opt/occular-models` with the path to the transferred folder.

```python
import os

os.environ["HF_HUB_CACHE"] = "/opt/occular-models/hub"
os.environ["OCCULAR_LM_DIR"] = "/opt/occular-models/lm-ru"
os.environ["HF_HUB_OFFLINE"] = "1"

from occular import ocr

print(ocr("document.png"))
```

`HF_HUB_OFFLINE=1` disables network requests from the Hugging Face client. If the library cannot find the models, run `from occular import model_info` followed by `model_info()` in the same environment. Compare the reported paths with the actual file locations. When copying the cache, preserve the `blobs`, `refs`, and `snapshots` directories.
