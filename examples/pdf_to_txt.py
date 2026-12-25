from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory

import pymupdf
from occular import OCRPipeline

parser = ArgumentParser()
parser.add_argument("pdf", type=Path)
parser.add_argument("--uvdoc", default=True, help="Путь к локальной модели UVDoc")
args = parser.parse_args()

reader = OCRPipeline(orientation=True, unwarp=args.uvdoc, num_threads=2)
output = args.pdf.with_name(args.pdf.stem + "-txt")
output.mkdir(exist_ok=True)

with pymupdf.open(args.pdf) as doc, TemporaryDirectory() as folder:
    image = Path(folder) / "page.png"
    for number, page in enumerate(doc, start=1):
        page.get_pixmap(dpi=300, colorspace=pymupdf.csRGB, alpha=False).save(str(image))
        text = reader.get_text(str(image))
        path = output / f"page-{number:03}.txt"
        path.write_text(text, encoding="utf-8")
        print(path)
