🌐 [English](Performance-and-GPU) · **Русский**

# Ускорьте пакетную обработку

[Установите 0.5.1 и скачайте примеры](Getting-started-RU#запустите-блокноты).

Сначала обработайте несколько типичных страниц. Первый запуск включает подготовку моделей, поэтому измеряйте и последующие запуски.

## Переиспользуйте конвейер

Если приложение обрабатывает много изображений, создайте конвейер один раз:

```python
from occular import OCRPipeline

reader = OCRPipeline()
for filename in ["page1.png", "page2.png"]:
    print(reader.get_text(filename))
```

## Измерьте время после прогрева

Здесь измеряется второй вызов после явного прогрева на чеке из примера:

```python
from time import perf_counter
from occular import OCRPipeline

reader = OCRPipeline()
reader.get_text("receipt.jpg")  # warm up the models

started = perf_counter()
text = reader.get_text("receipt.jpg")
seconds = perf_counter() - started
print("Seconds for this page:", round(seconds, 2))
print("Recognized lines:", len(text.splitlines()))
```

Фактический вывод одного запуска на CPU:

```text
Seconds for this page: 12.23
Recognized lines: 43
```

Это воспроизводимый способ измерения, а не обещание скорости или сравнение с GPU. Время зависит от документа, оборудования и кеша моделей.

<details>
<summary>Открыть настоящий запуск в Jupyter: весь код виден</summary>

![Повторное использование конвейера и замер времени: весь код блокнота и фактический вывод](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-timing.png)

</details>

[Скачать блокнот](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Timing.ipynb) · [receipt.jpg](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt.jpg)



## Обрабатывайте страницы PDF параллельно

```bash
ocr document.pdf --workers 2
```

Попробуйте 1, 2 и 4 обработчика. Большее число требует больше памяти, поэтому иногда только мешает. [Использование обработчиков из Python →](Technical-notes-RU#параллельные-обработчики)

## Есть NVIDIA GPU?

Установите зависимости CUDA:

```bash
python -m pip install "occular-ocr[gpu]==0.5.1"
```

Затем запросите выполнение на GPU:

```python
from occular import ocr

text = ocr("scan.png", gpu=True)
```

## Проверьте, что действительно работает на CUDA

Для этой полной проверки используйте окружение с поддержкой GPU:

```python
import onnxruntime as ort

print("Installed runtime providers:")
print(ort.get_available_providers())
```

```python
from occular import ocr

text = ocr("receipt.jpg", gpu=True)
print("\n".join(text.splitlines()[:5]))
```

Выбранные фактические сообщения запуска из показанного примера:

```text
Loaded DBNet detector (GPU/CUDA, threads=8)
Loaded SVTR recognizer (vocab=185 chars, GPU/CUDA, threads=8)
```

И детектор, и распознаватель сообщили `GPU/CUDA`. Одного списка доступных провайдеров недостаточно, чтобы подтвердить запуск сессий на CUDA. На другом компьютере может появиться сообщение о переходе на CPU.

<details>
<summary>Открыть настоящий запуск в Jupyter: весь код виден</summary>

![Запрос выполнения на CUDA: весь код блокнота и фактический вывод](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-gpu.png)

</details>

[Скачать блокнот](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/GPU.ipynb) · [receipt.jpg](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt.jpg)



Нужны совместимые драйвер NVIDIA и платформа. Читайте сообщения запуска: если CUDA не загрузится, Occular может перейти на CPU.

<details>
<summary>Что ещё можно настроить?</summary>

- `num_threads` управляет работой внутри страницы; `workers` — параллельными задачами.
- По умолчанию используется лёгкий распознаватель `svtr_lcnet`. Для сравнения точности попробуйте `recognizer="svtr_t"`, но его выполнение требует больше ресурсов.
- `reading_order=False` пропускает упорядочивание по макету, если оно не нужно приложению.
- `lm=False` отключает декодирование с языковой моделью. Проверьте качество, прежде чем оставлять её выключенной.
- Для обработки PDF на GPU начните с одного обработчика и следите за видеопамятью.

[Подробности об обработчиках, потоках и среде выполнения →](Technical-notes-RU#параллельные-обработчики)

</details>
