**English** · [Русский](Languages-RU)

# Supported languages

Occular-OCR supports 14 languages. By default it uses a shared model for Russian and English. Pass `languages="auto"` to detect the language across all 14.

| Document language | Python | Command line |
|---|---|---|
| Russian and English | `ocr("page.png")` | `ocr page.png` |
| Ukrainian | `ocr("page.png", languages=["uk"])` | `ocr page.png --lang uk` |
| Russian and Ukrainian | `ocr("page.png", languages=["ru", "uk"])` | `ocr page.png --lang ru,uk` |
| Unknown | `ocr("page.png", languages="auto")` | `ocr page.png --lang auto` |

## When you know the language

Use `uk` for this Ukrainian application. The library applies Ukrainian settings to every line, including the short heading and date.

![Application written in Ukrainian](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/ukrainian.png)

```python
from occular import ocr

text = ocr("ukrainian.png", languages=["uk"])
print(text)
```

```text
Заява
Прошу надати відпустку з 12 березня.
Дата: 10.03.2026
```

[ukrainian.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/ukrainian.png) · [Jupyter Notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Languages.ipynb)

## Multilingual pages

The [notice](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/bilingual.png) below repeats the same message in Russian and Ukrainian. Specify both codes so the library can choose between them for each line.

![First two lines recognized in Russian and the next two in Ukrainian](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/line-languages.png)

The labels on the right show the language selected for each line. They appear only in the illustration. `ocr()` returns the text alone.

```python
from occular import ocr

text = ocr("bilingual.png", languages=["ru", "uk"])
print(text)
```

```text
Прием документов
Заявления принимаются до конца апреля.
Прийом документів
Заяви приймаються до кінця квітня.
```

If you do not know which languages to expect, enable automatic detection.

```python
text = ocr("bilingual.png", languages="auto")
```

Both modes choose one language for the entire line. If a line mixes two languages, individual words share the same setting.

## Language codes

| Language | Code | Language | Code |
|---|---|---|---|
| English | `en` | Macedonian | `mk` |
| Bashkir | `ba` | Mongolian | `mn` |
| Belarusian | `be` | Russian | `ru` |
| Bulgarian | `bg` | Serbian | `sr` |
| Kazakh | `kk` | Tajik | `tg` |
| Kyrgyz | `ky` | Tatar | `tt` |
| Ukrainian | `uk` | Chuvash | `cv` |

The 12 additional languages support Cyrillic script. For example, `sr` is for Serbian written in Cyrillic.

## How the library selects a model

Occular-OCR 0.5.2 uses two recognizers. One handles Russian and English and the other covers the remaining 12 languages.

- **Russian and English.** Both use the same model. English phrases in a Russian document require no configuration changes.
- **One additional language.** The library applies the corresponding decoding settings directly. For example, Ukrainian uses a Ukrainian language model.
- **Mixed documents.** For `ru` and `uk`, the library first produces a preliminary reading of each line and identifies its language from character sequences. The Russian-English model processes Russian lines again, while Ukrainian lines use `uk` decoding settings.

Short lines such as dates and document numbers contain few language clues. Specify the language explicitly if you know it applies to the entire document.

[Decoding and confidence](https://github.com/Bodhi42/Occular-ocr/wiki/Decoding-and-confidence) · [Models and offline use](https://github.com/Bodhi42/Occular-ocr/wiki/Models-and-offline-use) · [Command line](https://github.com/Bodhi42/Occular-ocr/wiki/Command-line)
