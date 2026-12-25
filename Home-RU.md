[English](Home) · **Русский**

# Occular-OCR

Occular-OCR — библиотека Python для распознавания текста на сканах, фотографиях и в PDF. По умолчанию она читает русский и английский текст. Вместе с текстом можно получить координаты строк, порядок чтения и структуру таблиц.

## Документ → результат

![Фрагмент чека](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-header-pao.png)

Скачайте [чек](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-pao.png) и выведите первые четыре строки.

```python
from occular import ocr

text = ocr("receipt-pao.png")
print("\n".join(text.splitlines()[:4]))
```

```text
СУПЕРМАРКЕТ «ВОЛГА-МАРКЕТ»
ул. Белинского, 32
ПАО «Волга-Ритейл»
ИНН 5260998741
```

## С чего начать

[Быстрый старт](Getting-started-RU) · [Как работает Occular-OCR](How-OCR-works-RU) · [Python API](Python-API-RU)

| Задача | Раздел |
|---|---|
| Повернуть фотографию или выровнять скан | [Предобработка](Preprocessing-RU) |
| Прочитать страницу с несколькими колонками | [Порядок чтения](Layout-and-reading-order-RU) |
| Получить строки, столбцы и ячейки | [Таблицы](Tables-RU) |
| Обработать PDF и нанести рамки на страницы | [PDF и координаты](PDFs-and-coordinates-RU) |
| Выбрать язык распознавания | [Языки](Languages-RU) |
| Развернуть библиотеку без доступа к интернету | [Модели и работа без интернета](Models-and-offline-use-RU) |
| Сохранить результат в JSON, CSV или TXT | [Рецепты](Recipes-RU) |
| Разобраться с ошибкой | [Устранение неполадок](Troubleshooting-RU) |
