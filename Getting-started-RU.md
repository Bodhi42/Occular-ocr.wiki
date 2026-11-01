🌐 [English](Getting-started) · **Русский**

# Ваш первый документ

Превратите изображение документа в текст, который можно скопировать, найти поиском или сохранить. Для изображения возвращается строка, для PDF — по одной строке на страницу.

## Установка

Выполните эту команду в Python-окружении проекта. Matplotlib нужен для показа изображения из примера:

```bash
python -m pip install "occular-ocr==0.5.1" matplotlib
```

Первый вызов OCR скачивает файлы моделей, поэтому ему нужен интернет. Следующие вызовы используют их повторно. Эти страницы описывают версию **0.5.1**; файлы моделей могут меняться независимо от пакета. Для развёртывания с фиксированными версиями см. [воспроизводимость без интернета](Technical-notes-RU#модели-и-работа-без-интернета).

## Распознайте изображение из примера

Скачайте [sample.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/sample.png) в текущую рабочую папку. В Python или Jupyter:

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 3))
plt.imshow(plt.imread("sample.png"))
plt.axis("off")
plt.show()
```

```python
from occular import ocr

text = ocr("sample.png")
print(text)
```

Фактически возвращённый текст без сообщений о загрузке моделей:

```text
INVOICE147
Paper:2packs
Total:200.00
```

Пропущенные пробелы в `INVOICE147` и `Paper:2packs` — настоящие ошибки OCR. Сверяйте важные значения с изображением. Русский и английский поддерживаются по умолчанию.

<details>
<summary>Открыть настоящий запуск в Jupyter: весь код виден</summary>

![Действительно выполненный блокнот, весь код виден](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-quickstart.png)

</details>

[Блокнот первого примера](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Quickstart.ipynb)

## Сохраните текст

```python
from pathlib import Path
from occular import ocr

Path("result.txt").write_text(ocr("sample.png"), encoding="utf-8")
```

В текущей папке появится `result.txt`. Для PDF [перейдите к примеру с PDF](PDFs-and-coordinates-RU): вместо распознавания изображения страницы может извлекаться уже имеющийся текст.

## Запустите блокноты

На каждой странице о функции есть ссылки на её блокнот и входной файл. Чтобы получить весь комплект:

1. Скачайте [ZIP с примерами](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Occular-OCR-examples.zip) и распакуйте в папку.
2. В этой папке установите зависимости блокнотов и запустите Jupyter:

```bash
python -m pip install "occular-ocr==0.5.1" jupyterlab matplotlib
python -m jupyterlab
```

3. Откройте блокнот и выполняйте ячейки по порядку. Держите входные файлы рядом с блокнотом и не меняйте имена, указанные в коде. В ZIP есть README и все входные файлы; `Simple-OCR.ipynb` использует `receipt.jpg`.

Пакет устанавливает NumPy, Pillow и PyMuPDF, которые нужны в примерах. Для блокнота с GPU дополнительно нужна [настройка GPU](Performance-and-GPU-RU#есть-nvidia-gpu). Обычным Python-скриптам достаточно Occular; Matplotlib и Jupyter нужны для примеров с иллюстрациями. Все ячейки с кодом видны; используются обычные Matplotlib и `print()`.

Если установка не удалась, попробуйте чистое окружение Python 3.11 или 3.12 с совместимыми готовыми пакетами ONNX Runtime. Ошибки импорта и загрузки моделей разобраны в [решении проблем](Troubleshooting-RU).

Далее: [Что происходит между изображением и текстом](How-OCR-works-RU).
