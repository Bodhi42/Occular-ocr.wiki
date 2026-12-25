[English](https://github.com/Bodhi42/Occular-ocr/wiki/PDFs-and-coordinates) · **Русский**

# Обработка PDF и координаты строк

Occular-OCR выбирает способ обработки для каждой страницы отдельно. Если библиотека находит хотя бы одну непустую строку в текстовом слое PDF, она извлекает текст этого слоя. В остальных случаях она преобразует страницу в изображение и запускает OCR.

## Получение текста

Для PDF функция `ocr()` возвращает список строк. Каждый элемент содержит весь текст одной страницы с переносами строк.

```python
from occular import ocr

for number, text in enumerate(ocr("scan.pdf"), start=1):
    print(f"Страница {number}")
    print(text)
```

## Как узнать, сработал ли OCR

Скачайте две версии одного договора — [text.pdf](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/text.pdf) с текстовым слоем и [scan.pdf](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/scan.pdf) со сканом. Вызовите `process_pdf()` и сравните поле `method` у первых страниц.

```python
from occular import OCRPipeline, Settings

reader = OCRPipeline(Settings(deskew=False))
pages = {}

for filename in ("text.pdf", "scan.pdf"):
    page = reader.process_pdf(filename, dpi=300, workers=1)[0]
    pages[filename] = page
    print(filename, page["page"], page["method"])
```

```text
text.pdf 1 text
scan.pdf 1 ocr
```

| Значение method | Источник текста | Единицы координат |
|---|---|---|
| `text` | Текстовый слой PDF | Пункты PDF |
| `ocr` | Изображение страницы | Пиксели обработанного изображения |

В примерах коррекция наклона отключена, чтобы рамки OCR можно было нанести на исходное изображение страницы.

## Почему вместо договора вернулся только номер страницы

В файле `mixed.pdf` договор занимает почти всю страницу, но хранится в виде изображения. В текстовом слое есть только номер страницы.

![Скан договора и номер страницы в текстовом слое](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/mixed-page.png)

Файл `mixed.pdf` можно получить из `scan.pdf` с помощью PyMuPDF.

```python
import pymupdf

with pymupdf.open("scan.pdf") as doc:
    doc[0].insert_text((295, 820), "1", fontsize=11)
    doc.save("mixed.pdf")
```

Для выбора режима `text` достаточно одной цифры. Поэтому при обычном вызове библиотека возвращает только `1`. Чтобы распознать договор целиком, передайте `force_ocr=True`.

```python
for force in (False, True):
    page = reader.process_pdf("mixed.pdf", force_ocr=force, workers=1)[0]
    print(page["method"], len(page["results"]))
```

```text
text 1
ocr 41
```

Второе число показывает количество строк в результате. Параметр `force_ocr=True` действует на все страницы файла. Он пригодится и для пересканированных документов с устаревшим текстовым слоем. Исходный PDF остаётся без изменений.

## Как нанести координаты строк на изображение

Поле `quad` содержит четыре вершины рамки строки. У каждой вершины две координаты — расстояние от левого края страницы по горизонтали и от верхнего края по вертикали.

Сравним первую вершину рамки заголовка в двух версиях договора. Используем словарь `pages` из примера выше.

```python
for filename, page in pages.items():
    x, y = page["results"][0]["quad"][0]
    print(filename, round(x, 1), round(y, 1))
```

```text
text.pdf 156.3 58.6
scan.pdf 649.5 252.1
```

Цветная точка отмечает левый верхний угол рамки заголовка. Пунктир показывает его координаты относительно начала страницы (0, 0). Серые рамки отмечают остальные строки на этом фрагменте.

![Координаты заголовка в пунктах PDF и пикселях при 300 DPI](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/pdf-coordinates.png)

В одном дюйме 72 пункта PDF. Чтобы перевести пункты в пиксели, умножьте обе координаты на `dpi / 72`. Для обратного перевода используйте `72 / dpi`.

При 300 DPI первая точка из текстового слоя попадает в **(651,4; 244,0)** пикселя. Детектор OCR нашёл угол в **(649,5; 252,1)**. Границы немного различаются, потому что в первом случае рамку задаёт текстовый слой, а во втором её определяет модель по изображению.

### Перевод всех четырёх вершин в пиксели

```python
def quad_in_pixels(page, line, dpi):
    scale = dpi / 72 if page["method"] == "text" else 1
    return [(round(x * scale), round(y * scale)) for x, y in line["quad"]]

for filename, page in pages.items():
    quad = quad_in_pixels(page, page["results"][0], dpi=300)
    print(filename, quad[0])
```

```text
text.pdf (651, 244)
scan.pdf (650, 252)
```

Этот пример рассчитан на страницы без поворота и обрезки. Изображение для отрисовки должно иметь то же разрешение, что и при OCR. Если библиотека выровняла наклон, координаты относятся к выровненному изображению. Для страницы с поворотом в метаданных PDF при переносе координат текстового слоя нужно также учесть поворот.

## Параметры обработки

- `dpi` задаёт разрешение при преобразовании страницы в изображение. По умолчанию используется 300 DPI. Увеличение разрешения повышает расход памяти.
- `workers` задаёт число процессов для обработки страниц. В примерах `workers=1` включает последовательную обработку.
- В версии 0.5.2 для коррекции ориентации и изгиба страницы сначала [преобразуйте PDF в изображения](https://github.com/Bodhi42/Occular-ocr/wiki/Recipes-RU#выровняйте-сфотографированные-страницы-внутри-pdf).

[Предобработка](https://github.com/Bodhi42/Occular-ocr/wiki/Preprocessing-RU) · [Производительность](https://github.com/Bodhi42/Occular-ocr/wiki/Performance-and-GPU-RU) · [Python API](https://github.com/Bodhi42/Occular-ocr/wiki/Python-API-RU)
