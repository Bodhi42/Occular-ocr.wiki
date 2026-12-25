[English](https://github.com/Bodhi42/Occular-ocr/wiki/Recipes) · **Русский**

# Рецепты

| Задача | Пример | Результат |
|---|---|---|
| Передать текст, координаты и ячейки в приложение | [Счёт в JSON](#сохраните-текст-и-таблицы-в-json) | Один файл на изображение |
| Открыть таблицы в Excel или LibreOffice | [JSON в CSV](#сохраните-таблицу-в-csv) | Отдельный файл для каждой таблицы |
| Распознать фотографии, собранные в PDF | [PDF в TXT](#выровняйте-сфотографированные-страницы-внутри-pdf) | Отдельный файл для каждой страницы |

Для первых двух рецептов возьмём [счёт](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/invoice.png) из раздела [«Распознавание таблиц»](https://github.com/Bodhi42/Occular-ocr/wiki/Tables-RU). На нём две таблицы — банковские реквизиты и перечень услуг. Распознавать счёт нужно только один раз. Если у вас уже есть [invoice.json](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/invoice.json), переходите сразу к экспорту в CSV.

![На счёте выделены таблицы банковских реквизитов и услуг](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/invoice-tables.png)

## Сохраните текст и таблицы в JSON

Положите [export_invoice.py](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/export_invoice.py) рядом с `invoice.png` и запустите `python export_invoice.py` из этой папки.

```python
import json
from pathlib import Path

from occular import ocr_detailed

lines = ocr_detailed("invoice.png", tables=True, deskew=False, num_threads=2)
data = {"results": list(lines), "tables": lines.tables}
Path("invoice.json").write_text(
    json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
)
```

В `invoice.json` появятся два поля.

- `results` — 64 строки с текстом, координатами и оценками уверенности.
- `tables` — две таблицы с границами, размерами сетки и содержимым ячеек. Поля `rowspan` и `colspan` показывают, сколько строк и столбцов занимает ячейка.

У результата обработки изображения таблицы хранятся в атрибуте `lines.tables`. Если сохранить только `list(lines)`, в JSON попадут строки без структуры таблиц. Для этого ровного скана мы отключили `deskew`, чтобы координаты можно было нанести прямо на исходное изображение.

## Сохраните таблицу в CSV

Скачайте [export_csv.py](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/export_csv.py) в папку с `invoice.json` и выполните `python export_csv.py`. Для этого шага достаточно стандартной библиотеки Python.

```python
import csv
import json
from pathlib import Path

data = json.loads(Path("invoice.json").read_text(encoding="utf-8"))
for number, table in enumerate(data["tables"], start=1):
    rows = [[""] * table["n_cols"] for _ in range(table["n_rows"])]
    for cell in table["cells"]:
        rows[cell["r"]][cell["c"]] = cell["text"]

    path = Path(f"table-{number}.csv")
    with path.open("w", encoding="utf-8-sig", newline="") as file:
        csv.writer(file, delimiter=";").writerows(rows)
    print(path, table["n_rows"], "×", table["n_cols"])
```

| Файл | Содержимое | Строки × столбцы |
|---|---|---|
| [table-1.csv](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/table-1.csv) | Банковские реквизиты | 4 × 3 |
| [table-2.csv](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/table-2.csv) | Услуги, количество, цены и суммы | 5 × 6 |

Первая позиция из `table-2.csv`

```text
1;Транспортно-экспедиционные услуги по маршруту Нижний Новгород — Казань;4;рейс;18 500,00;74 000,00
```

Если Excel открыл всю строку в одном столбце, при импорте выберите разделитель «точка с запятой» и кодировку UTF-8. Тогда запятые в суммах останутся внутри ячеек. Для банковских счетов и других длинных номеров задайте столбцам текстовый формат, чтобы сохранить все цифры.

В CSV текст объединённой ячейки попадает в левую верхнюю позицию. Если хотите восстановить объединения, сохраните и JSON.

## Выровняйте сфотографированные страницы внутри PDF

В Occular OCR 0.5.2 метод `process_pdf()` пропускает поворот всей страницы и коррекцию изгиба. Для фотографий внутри PDF можно отрисовать каждую страницу в PNG и передать её в `get_text()`. Для изображений этот метод вызывает `process_image()` с настройками конвейера.

Скачайте [pdf_to_txt.py](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/pdf_to_txt.py) и запустите его со своим документом. Для проверки запуска подойдёт [text.pdf](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/text.pdf) из раздела про PDF. В нём одна прямая страница с текстовым слоем. Скрипт распознает её заново по изображению.

```bash
python pdf_to_txt.py text.pdf
```

Основная часть скрипта для файла `text.pdf`

```python
from pathlib import Path
from tempfile import TemporaryDirectory

import pymupdf
from occular import OCRPipeline

reader = OCRPipeline(orientation=True, unwarp=True, num_threads=2)
output = Path("text-txt")
output.mkdir(exist_ok=True)

with pymupdf.open("text.pdf") as doc, TemporaryDirectory() as folder:
    image = Path(folder) / "page.png"
    for number, page in enumerate(doc, start=1):
        page.get_pixmap(dpi=300, colorspace=pymupdf.csRGB, alpha=False).save(str(image))
        text = reader.get_text(str(image))
        path = output / f"page-{number:03}.txt"
        path.write_text(text, encoding="utf-8")
```

Текст первой страницы появится в `text-txt/page-001.txt`. При повторном запуске скрипт перезапишет одноимённые файлы. Временное изображение удалится, исходный PDF останется без изменений.

Если достаточно повернуть страницы, оставьте `orientation=True` и задайте `unwarp=False`. При `unwarp=True` библиотека выполняет OCR дважды, чтобы сравнить страницу до и после выпрямления.

[Предобработка](https://github.com/Bodhi42/Occular-ocr/wiki/Preprocessing-RU) · [Модели и работа без интернета](https://github.com/Bodhi42/Occular-ocr/wiki/Models-and-offline-use-RU)
