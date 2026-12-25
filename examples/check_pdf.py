from argparse import ArgumentParser

from occular import OCRPipeline


def main():
    parser = ArgumentParser(description="Сравнить извлечение текста и OCR в PDF")
    parser.add_argument("pdf", help="Путь к PDF")
    parser.add_argument("--force-ocr", action="store_true", help="Распознать все страницы")
    args = parser.parse_args()
    reader = OCRPipeline(num_threads=2)
    pages = reader.process_pdf(args.pdf, workers=1, force_ocr=args.force_ocr)
    for page in pages:
        print(f"Страница {page['page']} · {page['method']} · строк {len(page['results'])}")


if __name__ == "__main__":
    main()
