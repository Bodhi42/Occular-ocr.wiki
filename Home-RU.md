🌐 [English](Home) · **Русский**

# Получайте текст из документов

Occular-OCR — это OCR-комбайн, созданный специально для работы с документами.

Превращайте сканы и фотографии документов в текст для дальнейшей работы; при необходимости восстанавливайте порядок чтения и ячейки таблиц.

[Установите 0.5.1 и скачайте примеры](Getting-started-RU#запустите-блокноты).

## Документ → результат

Блокнот распознаёт весь синтетический чек. Чтобы результат было удобно сравнить с оригиналом, Matplotlib показывает только шапку, а `print()` выбирает первые четыре строки OCR:

![Выбранный фрагмент шапки чека, показанный настоящей ячейкой Matplotlib](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/receipt-header.png)

```python
from occular import ocr

text = ocr("receipt.jpg")
print("FIRST FOUR LINES — full image recognized")
print("\n".join(text.splitlines()[:4]))
```

Фактический выбранный текст; блокнот также печатает подпись фрагмента:

```text
СУПЕРМАРКЕТ «ВОЛГА-МАРКЕТ»
ул. Белинского, 32
00О «Волга-Ритейл»
ИНН 5260998741
```

В третьей строке получилось `00О` вместо `ООО`: результат OCR нужно проверять. [Запустите полный пример получения текста из изображения](Getting-started-RU#распознайте-изображение-из-примера) или откройте блокнот с чеком ниже.

<details>
<summary>Открыть настоящий запуск в Jupyter: весь код виден</summary>

![Блокнот Jupyter со всем кодом: Matplotlib показывает чек, print — распознанный текст](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/jupyter-matplotlib-print.png)

</details>

[Скачать блокнот](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Simple-OCR.ipynb) · [Изображение чека](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/receipt.jpg)

## Попробуйте

Выполните эти команды в **терминале**.

Установите один раз:

```bash
python -m pip install "occular-ocr==0.5.1"
```

Распознайте документ:

```bash
ocr scan.png
```

![Терминал выполняет ocr scan.png и выводит распознанный текст](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/terminal-cli.png)

[Скачать скан из примера](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/scan.png)

Текст появится в терминале. Вместо изображения можно передать `scan.pdf`. Первый запуск скачивает модели, поэтому занимает больше времени.

**Работаете в Python или Jupyter?** [Начните с примера в три строки →](Getting-started-RU)

## Что вы хотите сделать?

- **Исправить наклон или поворот фотографии** → [Выровнять страницу](Preprocessing-RU)
- **Прочитать страницу с двумя колонками** → [Сохранить правильный порядок чтения](Layout-and-reading-order-RU)
- **Извлечь таблицу из счёта** → [Распознать таблицы](Tables-RU)
- **Прочитать PDF со старым или повреждённым текстовым слоем** → [Работать с PDF](PDFs-and-coordinates-RU)
- **Прочитать текст на украинском, казахском или другом поддерживаемом языке** → [Выбрать язык](Languages-RU)
- **Обработать папку сканов** → [Использовать командную строку](Command-line-RU)

Что-то не так? [Найдите свой случай →](Troubleshooting-RU)
