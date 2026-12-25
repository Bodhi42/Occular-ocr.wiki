[English](https://github.com/Bodhi42/Occular-ocr/wiki/Python-API) · **Русский**

# Python API

Если нужен только текст, вызовите `ocr()`. Для доступа к координатам строк и оценкам уверенности используйте `ocr_detailed()`. При обработке нескольких файлов создайте один экземпляр `OCRPipeline`, чтобы повторно использовать загруженные модели.

| Результат | Один вызов | Через OCRPipeline |
|---|---|---|
| Текст изображения | `ocr(path)` | `reader.get_text(path)` |
| Текст PDF по страницам | `ocr(path)` | `reader.get_text(path)` |
| Строки изображения с координатами | `ocr_detailed(path)` | `reader.process_image(path)` |
| Страницы PDF со строками и координатами | `ocr_detailed(path)` | `reader.process_pdf(path)` |

Для примеров понадобятся [фрагмент чека](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-header-pao.png) и [договор в PDF](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/text.pdf). Сохраните оба файла рядом со скриптом.

## Получение текста

```python
from occular import ocr

text = ocr("receipt-header-pao.png", deskew=False)
print(text)
```

```text
СУПЕРМАРКЕТ «ВОЛГА-МАРКЕТ»
ул. Белинского, 32
ПАО «Волга-Ритейл»
ИНН 5260998741
```

Для изображения `ocr()` возвращает строку с переносами, для PDF — список строк, по одной на страницу. У чека уже выровнен наклон, поэтому в примерах отключена коррекция `deskew`.

## Координаты и уверенность

Вызовем `ocr_detailed()` для того же изображения. Третья строка чека находится в элементе `lines[2]`, поскольку индексация начинается с нуля.

```python
from occular import ocr_detailed

lines = ocr_detailed("receipt-header-pao.png", deskew=False)
line = lines[2]

print(line["text"])
print(round(line["confidence"], 4))
print([(round(x), round(y)) for x, y in line["quad"]])
```

```text
ПАО «Волга-Ритейл»
0.9969
[(108, 122), (406, 122), (406, 145), (108, 145)]
```

![Третья строка чека и поля результата OCR](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/receipt-api.png)

- `text` — распознанная строка.
- `confidence` — оценка уверенности распознавателя. Значение 0,99 не гарантирует, что 99 из 100 таких строк распознаны без ошибок.
- `quad` — четыре точки рамки. Для изображения координаты заданы в пикселях от левого верхнего угла обработанной страницы. В примере они округлены только при выводе.

При включённом анализе структуры поля `layout_region` и `layout_label` связывают строку с областью страницы. Для строк внутри таблиц при `tables=True` добавляются `table` и `cell`. Необязательные поля удобно читать через `line.get("layout_label")`.

## Переиспользуемый конвейер с настройками

```python
from occular import OCRPipeline, Settings

reader = OCRPipeline(Settings(deskew=False))

for path in ("receipt-header-pao.png", "text.pdf"):
    result = reader.get_text(path)
    pages = [result] if isinstance(result, str) else result
    for number, text in enumerate(pages, start=1):
        print(path, number, text.partition("\n")[0])
```

Для изображений `reader.process_image(path)` возвращает такой же список строк с координатами, как `ocr_detailed(path)`. Если нужно получить и текст, и рамки, можно сразу прочитать `line["text"]` у каждой строки без второго вызова OCR.

## PDF с координатами

Для PDF список имеет дополнительный уровень вложенности. Сначала выберите страницу, затем строку внутри `results`.

```python
pages = reader.process_pdf("text.pdf", dpi=300, workers=1)
page = pages[0]

print(page["page"], page["method"])
if page["results"]:
    print(page["results"][0]["text"])
```

```text
1 text
ДОГОВОР ВОЗМЕЗДНОГО ОКАЗАНИЯ УСЛУГ № 42/ПС
```

У первой страницы индекс `0`, а номер в поле `page` равен `1`. Поле `method` определяет единицы координат.

- `text` — текст извлечён из PDF. Координаты заданы в пунктах PDF. Библиотека присваивает таким строкам `confidence=1.0` без оценки качества текста.
- `ocr` — распознано изображение страницы. Координаты заданы в пикселях.

[Пересчёт координат и примеры смешанных PDF](https://github.com/Bodhi42/Occular-ocr/wiki/PDFs-and-coordinates-RU)

### Параметры обработки PDF

Эти параметры принимают `reader.process_pdf()` и `reader.get_text()` при работе с PDF.

| Параметр | По умолчанию | Назначение |
|---|---|---|
| `dpi` | `300` | Разрешение изображения страницы для OCR |
| `force_ocr` | `False` | Распознать все страницы, даже если в PDF уже есть текст |
| `workers` | `None` | Число процессов выбирается автоматически. Для последовательной обработки укажите `1` |

## Параметры распознавания

Первые девять параметров можно передать в `ocr()`, `ocr_detailed()` или `Settings`. Параметры `unwarp` и `detector` задаются при создании конвейера.

| Параметр | По умолчанию | Назначение |
|---|---|---|
| `deskew` | `True` | [Коррекция наклона](https://github.com/Bodhi42/Occular-ocr/wiki/Preprocessing-RU) и ориентации отдельных строк |
| `orientation` | `False` | Коррекция поворота всего изображения на 90°, 180° или 270° |
| `reading_order` | `True` | [Восстановление порядка чтения](https://github.com/Bodhi42/Occular-ocr/wiki/Layout-and-reading-order-RU) |
| `tables` | `False` | [Распознавание структуры таблиц](https://github.com/Bodhi42/Occular-ocr/wiki/Tables-RU) |
| `languages` | `None` | Русский и английский. Можно передать [список кодов](https://github.com/Bodhi42/Occular-ocr/wiki/Languages-RU) или `"auto"` |
| `lm` | `True` | Использовать языковую модель при декодировании, если она предусмотрена для языка |
| `gpu` | `False` | [Вычисления на GPU](https://github.com/Bodhi42/Occular-ocr/wiki/Performance-and-GPU-RU) через CUDA |
| `num_threads` | `None` | Число потоков на страницу. По умолчанию до восьми доступных логических процессоров |
| `recognizer` | `None` | Распознаватель. По умолчанию `svtr_lcnet`, альтернатива — `svtr_t` |
| `unwarp` | `False` | Коррекция изгиба страницы на изображении |
| `detector` | `None` | Детектор текста. По умолчанию `dbnet-onnx` |

При передаче объекта `Settings` конвейер берёт настройки из него. Например, чтобы включить таблицы и GPU, используйте `OCRPipeline(Settings(tables=True, gpu=True))`.

Для изображений при `tables=True` структура таблиц доступна в `lines.tables`, для PDF — в `page["tables"]`. Методы, возвращающие только текст, оформляют таблицы в Markdown.

## Дополнительные возможности

- [Анализ структуры](https://github.com/Bodhi42/Occular-ocr/wiki/Layout-and-reading-order-RU) — `LayoutDetector`, `LayoutRegion`, `LayoutResult`, `LAYOUT_LABELS`.
- [Работа с моделями](https://github.com/Bodhi42/Occular-ocr/wiki/Models-and-offline-use-RU) — `model_info()`, `WEIGHTS_DIR`, `download_layout()`, `layout_ready()`, `download_reading_order()`, `reading_order_ready()`.
- [Технические подробности](https://github.com/Bodhi42/Occular-ocr/wiki/Technical-notes-RU) — `TableRecognizer`, `get_optimal_workers()`, `Registry`.
