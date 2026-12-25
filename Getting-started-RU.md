[English](Getting-started) · **Русский**

# Быстрый старт

Установим Occular-OCR, распознаем фрагмент чека и сохраним результат в текстовый файл. Затем обработаем PDF по страницам.

## Установка

```bash
pip install occular-ocr
```

При первом запуске библиотека скачает модели. Для работы без интернета [подготовьте их заранее](Models-and-offline-use-RU).

## Распознайте изображение из примера

Скачайте [receipt-header-pao.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-header-pao.png) в папку, из которой запускаете Python.

![Фрагмент чека](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-header-pao.png)

```python
from occular import ocr

text = ocr("receipt-header-pao.png")
print(text)
```

```text
СУПЕРМАРКЕТ «ВОЛГА-МАРКЕТ»
ул. Белинского, 32
ПАО «Волга-Ритейл»
ИНН 5260998741
```

## Сохраните текст

Добавьте в конец скрипта две строки.

```python
from pathlib import Path

Path("result.txt").write_text(text, encoding="utf-8")
```

## Распознайте PDF

Скачайте [пример договора](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/scan.pdf) и сохраните его как `document.pdf`. Для PDF функция `ocr()` возвращает список строк, по одной на каждую страницу.

```python
from occular import ocr

pages = ocr("document.pdf")
for number, page in enumerate(pages, start=1):
    print(f"Страница {number}")
    print(page)
```

Если в PDF есть текстовый слой, библиотека по умолчанию извлечёт его. [Как принудительно распознать скан и получить координаты строк](PDFs-and-coordinates-RU).

## Запуск из терминала

```bash
ocr receipt-header-pao.png
```

[Другие команды CLI](Command-line-RU)

## Запустите блокноты

Скачайте [архив примеров](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Occular-OCR-examples.zip), распакуйте его и откройте папку в Jupyter. Файлы документов должны лежать рядом с блокнотами.

[Как работает Occular-OCR](How-OCR-works-RU) · [Python API](Python-API-RU) · [Рецепты](Recipes-RU)
