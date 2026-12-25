[English](https://github.com/Bodhi42/Occular-ocr/wiki/Layout-and-reading-order) · **Русский**

# Структура документа и порядок чтения

На газетной полосе заголовок «Речной вокзал откроют после ремонта в мае» занимает две строки. Если сортировать строки только по высоте, между началом заголовка и словом «мае» попадёт фраза о гололедице из соседней колонки.

По умолчанию Occular-OCR учитывает структуру страницы при определении порядка чтения. За это отвечает параметр `reading_order=True`.

## Как меняется порядок строк

Цифры на полях показывают позиции строк в результате OCR. Первые две позиции в обоих случаях занимают название газеты и сведения о выпуске.

![Порядок строк при выключенном и включённом анализе структуры](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/reading-order.png)

При `reading_order=False` части заголовка занимают позиции **4 и 6**. На позиции 5 стоит строка из правой колонки. При `reading_order=True` обе части заголовка идут подряд на позициях **3 и 4**. Следом начинается статья о вокзале.

### Сравнение на одном изображении

Скачайте [columns.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/columns.png) и положите файл рядом со скриптом.

```python
from occular import ocr_detailed

plain = ocr_detailed("columns.png", reading_order=False)
ordered = ocr_detailed("columns.png", reading_order=True)

for lines in (plain, ordered):
    for n, line in enumerate(lines, start=1):
        if line["text"].startswith("Речной вокзал") or line["text"] == "мае":
            print(n, line["text"])
    print()
```

```text
4 Речной вокзал откроют после ремонта в
6 мае

3 Речной вокзал откроют после ремонта в
4 мае
```

В этом примере Occular-OCR 0.5.2 вернул в обоих режимах одни и те же 79 строк. Изменилась только их последовательность.

## Как библиотека определяет порядок чтения

Модель анализа структуры страницы выделяет заголовки, абзацы, таблицы и другие области. На фрагменте газеты синим отмечены заголовки, зелёным — текстовые блоки.

![Области страницы по координатам LayoutDetector](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/layout-blocks.png)

1. Для каждой строки библиотека вычисляет, какую долю её площади покрывает каждый подходящий блок.
2. Строка попадает в блок с наибольшим покрытием, если оно превышает 30%. В остальных случаях строка образует отдельный блок.
3. Модель порядка чтения определяет последовательность блоков. Внутри каждого блока строки идут сверху вниз.

### Как узнать, к какому блоку относится строка

При включённом `reading_order` функция `ocr_detailed()` добавляет к каждой строке индекс области `layout_region` и её тип `layout_label`. Посмотрим на строки 3–5 из предыдущего примера.

```python
for n, line in enumerate(ordered[2:5], start=3):
    print(n, line["layout_region"], line["layout_label"])
```

```text
3 21 SectionHeader
4 21 SectionHeader
5 1 Text
```

Обе строки заголовка относятся к области 21, а начало статьи — к области 1. Индекс области обозначает её место в списке детектора. Порядок чтения задаёт последовательность строк в `ordered`. Если строку не удалось связать с областью, оба поля содержат `None`.

## Получите области страницы для своего приложения

Если нужны только координаты и типы областей, вызовите `LayoutDetector` отдельно. Распознавание текста при этом не запускается.

```python
from occular import LayoutDetector

page = LayoutDetector().detect("columns.png")
print(page.width, page.height)

for region in page.regions[:2]:
    box = tuple(round(v) for v in region.bbox)
    print(region.label, round(region.score, 2), box)
```

```text
1654 2339
Text 0.97 (141, 1388, 802, 1607)
Text 0.97 (141, 386, 800, 606)
```

| Поле | Значение |
|---|---|
| `label` | Тип области, например `Text`, `SectionHeader`, `Table` или `Picture` |
| `score` | Уверенность детектора в найденной области |
| `bbox` | Координаты левого верхнего и правого нижнего углов в пикселях, `(x1, y1, x2, y2)` |

Для области `Table` детектор возвращает границы всей таблицы. Чтобы получить отдельные ячейки, включите [распознавание таблиц](https://github.com/Bodhi42/Occular-ocr/wiki/Tables-RU).

При извлечении готового текста из [PDF](https://github.com/Bodhi42/Occular-ocr/wiki/PDFs-and-coordinates-RU) библиотека не применяет модель порядка чтения OCR.

[Python API](https://github.com/Bodhi42/Occular-ocr/wiki/Python-API-RU) · [Типы областей](https://github.com/Bodhi42/Occular-ocr/wiki/Technical-notes-RU#макет)
