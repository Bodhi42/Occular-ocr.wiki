[English](https://github.com/Bodhi42/Occular-ocr/wiki/Preprocessing) · **Русский**

# Предобработка изображений

Occular-OCR поддерживает три вида геометрической коррекции документов. Если включить все три, библиотека применит их в указанном порядке перед детекцией текста.

| Задача | Метод | Параметр | По умолчанию |
|---|---|---|---|
| Исправить небольшой наклон скана | FHT | `deskew` | Включено |
| Повернуть страницу на 90°, 180° или 270° | OriNet | `orientation` | Выключено |
| Выпрямить изогнутые строки | UVDoc | `unwarp` | Выключено |

## 1. Коррекция наклона (Deskew)

Если при сканировании лист лежал под углом, строки текста тоже будут наклонены. Occular-OCR оценивает общий наклон строк с помощью быстрого преобразования Хафа (FHT) и поворачивает страницу.

![Верхняя часть приказа до и после коррекции на 5,8°](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/deskew.png)

### Использование

Коррекция наклона включена по умолчанию. Чтобы отключить её, передайте `deskew=False`.

```python
from occular import ocr

text = ocr("tilted.jpg", deskew=True)
```

### Получение выровненного изображения

Функция `deskew_image()` возвращает изображение и угол коррекции в градусах. Её можно вызвать отдельно, без распознавания текста.

```python
import numpy as np
from PIL import Image
from occular.deskew import deskew_image

image = np.array(Image.open("tilted.jpg").convert("RGB"))
corrected, angle = deskew_image(image)

print(angle)
Image.fromarray(corrected).save("corrected.png")
```

```text
5.8
```

[tilted.jpg](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/tilted.jpg) · [Jupyter Notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Deskew.ipynb)

## 2. Определение ориентации страницы (Orientation)

Модель OriNet определяет, на сколько градусов страница повёрнута по часовой стрелке. На иллюстрации показаны все четыре ориентации одного документа.

![Документ в четырёх ориентациях](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/orientation.png)

Библиотека поворачивает страницу в обратную сторону. Если уверенность модели ниже `0.8`, изображение остаётся без изменений.

### Использование

```python
from occular import ocr

text = ocr("sideways.png", orientation=True)
```

### Получение ориентации и исправленного изображения

```python
import numpy as np
from PIL import Image
from occular.orientation import OrientationDetector

image = np.array(Image.open("sideways.png").convert("RGB"))
detector = OrientationDetector()
corrected, angle, score = detector.correct(image)

print(angle)
print(round(score, 3))
Image.fromarray(corrected).save("corrected.png")
```

```text
90
0.964
```

В файле `sideways.png` страница повёрнута на 90° вправо. Чтобы выровнять её, библиотека повернула изображение на 90° влево.

[sideways.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/sideways.png) · [Jupyter Notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Orientation.ipynb)

## 3. Коррекция изгиба страницы (Unwarping)

На фотографиях книжных разворотов строки часто изгибаются у корешка. Модель UVDoc оценивает форму страницы и выпрямляет её.

![Синтетическая страница до и после обработки моделью UVDoc](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/unwarp.png)

Справа показан результат UVDoc для файла `curved.png`. Чтобы использовать его для распознавания без сравнения с исходником, выберите `unwarp="always"`.

### Использование

```python
from occular import OCRPipeline, Settings

pipeline = OCRPipeline(Settings(unwarp=True))
lines = pipeline.process_image("curved.png")

for line in lines:
    print(line["text"])
```

### Режимы работы

| Значение | Поведение |
|---|---|
| `False` | Пропустить коррекцию изгиба |
| `True` | Распознать обе версии и сравнить результаты |
| `"always"` | Распознать только выпрямленную страницу |

В режиме `unwarp=True` библиотека выполняет два прохода OCR. Для каждой версии страницы она умножает длину каждой строки на уверенность распознавания и суммирует результаты.

$$
S = \sum_{i=1}^{N} L_i \cdot C_i
$$

Здесь $N$ — число строк, $L_i$ — длина строки в символах, $C_i$ — уверенность распознавания строки.

Библиотека выбирает выпрямленную страницу, если её оценка выше исходной более чем на 5%.

На примере `curved.png` в Occular-OCR 0.5.2 оценка выросла с 419,58 до 429,98, примерно на 2,5%. Поэтому в режиме `unwarp=True` библиотека выбрала результат распознавания исходной страницы.

[curved.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/curved.png) · [Jupyter Notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Dewarp.ipynb)

## Совместное использование

```python
from occular import OCRPipeline, Settings

settings = Settings(
    deskew=True,
    orientation=True,
    unwarp=True,
)

pipeline = OCRPipeline(settings)
lines = pipeline.process_image("document.jpg")
```

## Особенности использования

- Параметр `deskew=False` также отключает автоматическую коррекцию ориентации отдельных строк.
- В версии 0.5.2 для применения `orientation` и `unwarp` к PDF сначала преобразуйте страницы в изображения.
- Координаты найденного текста относятся к изображению после геометрической коррекции.

[Обработка PDF](https://github.com/Bodhi42/Occular-ocr/wiki/PDFs-and-coordinates-RU) · [Python API](https://github.com/Bodhi42/Occular-ocr/wiki/Python-API-RU)
