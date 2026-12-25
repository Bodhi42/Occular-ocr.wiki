[English](Models-and-offline-use) · **Русский**

# Модели и работа без интернета

Чтобы распознавать документы в закрытом контуре, скачайте модели на компьютере с доступом к Hugging Face и перенесите их вместе с библиотекой. В этом примере подготовим Occular OCR 0.5.2 для Linux и проверим на русском чеке, что распознавание работает без сети.

## 1. Скачайте модели

Сохраните в одной папке [prepare_models.py](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/prepare_models.py), [check_offline.py](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/check_offline.py) и [receipt-header-pao.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-header-pao.png). Откройте эту папку в терминале и выполните команды в виртуальном окружении.

```bash
python -m pip install "occular-ocr==0.5.2"
python prepare_models.py
```

Скрипт создаст папку `occular-models`. Семь файлов занимают около 459 МиБ.

| Что входит в комплект | Для чего нужно | Размер |
| --- | --- | ---: |
| Детектор DBNet | Находит текст на странице | 96 МиБ |
| Распознаватель SVTR и алфавит | Читает найденные строки | 29 МиБ |
| Две модели разметки | Выделяют блоки и определяют порядок чтения | 53 МиБ |
| Русская языковая модель и словарь | Помогают выбрать вариант распознавания строки | 280 МиБ |

Для таблиц, коррекции ориентации, выпрямления изогнутых страниц и дополнительных языков понадобятся другие модели. Если используете эти функции, проверьте их на своих документах до переноса.

## 2. Перенесите комплект

Если на целевом компьютере уже установлена та же версия Occular OCR, достаточно перенести папку `occular-models`, скрипт проверки и чек. Используйте архив, чтобы сохранить символические ссылки внутри кеша Hugging Face.

```bash
tar -czf offline.tar.gz occular-models check_offline.py receipt-header-pao.png
```

Если библиотеку тоже нужно установить без интернета, подготовьте пакеты на компьютере с такой же ОС, архитектурой и версией Python.

```bash
python -m pip download --only-binary=:all: -d wheels "occular-ocr==0.5.2"
```

Перенесите архив и папку `wheels` в закрытый контур. Распакуйте архив командой `tar -xzf offline.tar.gz`. Для установки из локальных пакетов выполните в целевом виртуальном окружении команду

```bash
python -m pip install --no-index --find-links=wheels "occular-ocr==0.5.2"
```

## 3. Проверьте распознавание

Запустите `python check_offline.py` на компьютере без доступа к сети. Скрипт проверит наличие моделей порядка чтения и распознает этот фрагмент чека.

![Фрагмент чека ПАО «Волга-Ритейл»](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/receipt-header-pao.png)

```text
reading_order_ready: True
СУПЕРМАРКЕТ «ВОЛГА-МАРКЕТ»
ул. Белинского, 32
ПАО «Волга-Ритейл»
ИНН 5260998741
```

## Как подключить модели в своём приложении

Задайте пути **до импорта** `occular`. Замените `/opt/occular-models` на путь к перенесённой папке.

```python
import os

os.environ["HF_HUB_CACHE"] = "/opt/occular-models/hub"
os.environ["OCCULAR_LM_DIR"] = "/opt/occular-models/lm-ru"
os.environ["HF_HUB_OFFLINE"] = "1"

from occular import ocr

print(ocr("document.png"))
```

`HF_HUB_OFFLINE=1` отключает сетевые запросы клиента Hugging Face. Если библиотека не находит модели, вызовите `from occular import model_info`, затем `model_info()` в том же окружении. Сверьте пути в отчёте с расположением файлов. При переносе кеша целиком должны сохраниться каталоги `blobs`, `refs` и `snapshots`.
