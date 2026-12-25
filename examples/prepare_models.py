from pathlib import Path
from huggingface_hub import hf_hub_download

root = Path(__file__).resolve().parent / "occular-models"
for name in (
    "detector_dbnet_fp32.onnx",
    "recognizer_svtr_lcnet_fp32.onnx",
    "recognizer_charset.txt",
    "layout_dfine_s144k_fp32.onnx",
    "layout_order_blocks_fp32.onnx",
):
    hf_hub_download("Shivin11/occular-ocr", name, cache_dir=str(root / "hub"))

for name in ("compact_lm.npz", "unigrams.txt"):
    hf_hub_download("Shivin11/occular-lm-ru", name, local_dir=str(root / "lm-ru"))

print(root)
