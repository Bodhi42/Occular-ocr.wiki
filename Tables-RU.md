[English](https://github.com/Bodhi42/Occular-ocr/wiki/Tables) · **Русский**

# Распознавание таблиц

В первой позиции счёта указаны четыре рейса по 18 500 рублей. На скане цена и сумма занимают по две строки. С параметром `tables=True` Occular-OCR собирает текст каждой ячейки и сохраняет его положение в таблице.

По умолчанию распознавание таблиц отключено. Для примеров скачайте [invoice.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/invoice.png).

## Таблица в тексте документа

Функция `ocr()` вставляет таблицы в текст документа в формате Markdown.

```python
from occular import ocr

text = ocr("invoice.png", tables=True, deskew=False)
print(text)
```

Фрагмент результата для первой позиции счёта

```text
| 1 | Транспортно-экспедиционные услуги по маршруту Нижний Новгород — Казань | 4 | рейс | 18 500,00 | 74 000,00 |
```

## Как получить таблицы отдельно

Функция `ocr_detailed()` возвращает строки документа. Для изображения список найденных таблиц доступен в атрибуте `lines.tables`. В примерах мы отключили коррекцию наклона, чтобы координаты совпадали с исходным сканом.

```python
from occular import ocr_detailed

lines = ocr_detailed("invoice.png", tables=True, deskew=False)

for i, table in enumerate(lines.tables):
    print(f"Таблица {i} — {table['n_rows']} × {table['n_cols']}")
```

```text
Таблица 0 — 4 × 3
Таблица 1 — 5 × 6
```

![Границы таблиц банковских реквизитов и позиций счёта](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/invoice-tables.png)

В этом документе первая таблица содержит банковские реквизиты, вторая — перечень услуг. В других счетах порядок может отличаться. Найдём таблицу услуг по заголовкам «Цена» и «Сумма».

```python
def is_item_table(table):
    headers = {
        cell["text"].strip().casefold()
        for cell in table["cells"]
        if cell["r"] == 0
    }
    return {"цена", "сумма"} <= headers

items = next((t for t in lines.tables if is_item_table(t)), None)
if items is None:
    raise ValueError("Таблица с заголовками «Цена» и «Сумма» не найдена")
```

## Как прочитать ячейку

Индексы строк и столбцов начинаются с нуля. В этом счёте строка `r=0` содержит заголовки, а `r=1` — первую услугу. Оранжевым выделены количество рейсов, цена за рейс и сумма.

![Индексы строк и столбцов таблицы услуг](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/invoice-cells.png)

Для доступа к ячейкам по паре индексов соберём словарь. Номера столбцов в примере соответствуют этому шаблону счёта.

```python
cells = {(cell["r"], cell["c"]): cell["text"] for cell in items["cells"]}

print("Количество", cells[1, 2])
print("Цена", cells[1, 4])
print("Сумма", cells[1, 5])
```

```text
Количество 4
Цена 18 500,00
Сумма 74 000,00
```

Значения ячеек возвращаются в виде строк. Перед вычислениями преобразуйте их в числа.

## Объединённые ячейки

В последней строке банковских реквизитов пустая ячейка справа занимает два столбца. У неё один адрес — `(3, 1)`.

![Ячейка в последней строке банковских реквизитов занимает два столбца](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/invoice-merge.png)

| Поле | Значение в примере | Описание |
|---|---|---|
| `r` | 3 | Индекс верхней строки |
| `c` | 1 | Индекс крайнего левого столбца |
| `rowspan` | 1 | Сколько строк занимает ячейка |
| `colspan` | 2 | Сколько столбцов занимает ячейка |
| `text` | `""` | Текст ячейки |

В Markdown текст объединённой ячейки помещается в верхнюю левую позицию, а остальные позиции остаются пустыми. Чтобы сохранить размеры объединений, запишите структуру таблиц в JSON.

```python
import json
from pathlib import Path

Path("tables.json").write_text(
    json.dumps(lines.tables, ensure_ascii=False, indent=2),
    encoding="utf-8",
)
```

## Таблицы в PDF

Для PDF функция `ocr_detailed()` возвращает список страниц. Таблицы каждой страницы хранятся в `page["tables"]`.

```python
from occular import ocr_detailed

pages = ocr_detailed("document.pdf", tables=True)
for number, page in enumerate(pages, start=1):
    print(f"Страница {number} — таблиц {len(page.get('tables', []))}")
```

[PDF и координаты](https://github.com/Bodhi42/Occular-ocr/wiki/PDFs-and-coordinates-RU) · [Экспорт в CSV](https://github.com/Bodhi42/Occular-ocr/wiki/Recipes-RU#сохраните-таблицу-в-csv) · [Python API](https://github.com/Bodhi42/Occular-ocr/wiki/Python-API-RU)
