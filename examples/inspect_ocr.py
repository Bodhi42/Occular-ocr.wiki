from importlib.metadata import version
from occular import Registry, get_optimal_workers

print("Occular OCR", version("occular-ocr"))
print("Детекторы", Registry.list_detectors())
print("Распознаватели", Registry.list_recognizers())
print("Обработчики", get_optimal_workers())
