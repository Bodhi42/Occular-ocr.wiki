🌐 [English](PDFs-and-coordinates) · **Русский**

# Распознавайте PDF

[Установите 0.5.1 и скачайте примеры](Getting-started-RU#запустите-блокноты).

PDF может содержать выделяемый текст, сканы или и то и другое. Occular выбирает способ обработки для каждой страницы:

- **Текст уже есть?** Извлечь его.
- **Страница — изображение?** Запустить OCR.

```python
from occular import ocr

for text in ocr("text.pdf"):
    print(text)
```

Возвращается по одной строке на страницу.

## Посмотрите, как обрабатывается каждый PDF

Одна и та же синтетическая страница доступна как выделяемый текст и как скан. Поле `method` каждой страницы показывает выбранный путь:

```python
from occular import OCRPipeline

reader = OCRPipeline()
for filename in ["text.pdf", "scan.pdf"]:
    pages = reader.process_pdf(filename, workers=1)
    for page in pages:
        print(filename, "page", page["page"], "method:", page["method"])
        print(page["results"][0]["text"])
```

```python
pages = reader.process_pdf("text.pdf", force_ocr=True, workers=1)
print("Forced recognition:", pages[0]["method"])
print(pages[0]["results"][0]["text"])
```

Выбранные строки фактического вывода; текст заголовка после каждого метода здесь опущен:

```text
text.pdf page 1 method: text
scan.pdf page 1 method: ocr
Forced recognition: ocr
```

`text` означает извлечение, `ocr` — распознавание отрисованного изображения. В блокноте после каждого результата также напечатан возвращённый заголовок.

<details>
<summary>Открыть настоящий запуск в Jupyter: весь код виден</summary>

![Извлечение текста PDF или OCR: весь код блокнота и фактический вывод](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-pdf-pages.png)

</details>

[Скачать блокнот](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/PDF-pages.ipynb) · [text.pdf](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/text.pdf) · [scan.pdf](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/scan.pdf)


## В PDF уже есть текст, но он неверный

Старый OCR-слой может содержать ошибки. По умолчанию Occular извлекает этот текст, а не исправляет его. Чтобы заново прочитать изображение страницы:

```python
from occular import OCRPipeline

reader = OCRPipeline()
pages = reader.process_pdf("old-ocr.pdf", force_ocr=True, workers=1)
for page in pages:
    for line in page["results"]:
        print(line["text"])
```

Вернутся свежие результаты OCR. Новый PDF с текстовым поиском при этом не сохраняется.

## Нужна скорость или распознавание мелкого текста?

`process_pdf()` также принимает `workers` и `dpi`. Начните с 300 DPI и одного обработчика; [настройте скорость здесь](Performance-and-GPU-RU).

<details>
<summary>Рамки и страницы, частично состоящие из скана</summary>

Проверьте `page["method"]`: `"text"` означает извлечение, `"ocr"` — распознавание отрисованного изображения.

Любой непустой извлечённый текст может включить путь извлечения, даже если остальная страница — скан. Для таких смешанных страниц тоже полезен `force_ocr=True`.

**Единицы координат различаются:** для извлечённого текста используются пункты PDF, для OCR — пиксели обработанного изображения. [Руководство по координатам →](Technical-notes-RU#координаты-pdf)

В 0.5.1 путь OCR для PDF не применяет коррекцию ориентации страницы и выравнивание изгиба. [При необходимости используйте рецепт с изображениями страниц →](Recipes-RU#выровняйте-сфотографированные-страницы-внутри-pdf)

</details>
