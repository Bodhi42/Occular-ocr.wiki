🌐 **English** · [Русский](Languages-RU)

# Choose a language

Read a supported Cyrillic-language document with its own recognizer and decoding configuration, instead of treating every line as Russian or English.

[Install 0.5.1 and get the sample files](Getting-started#run-the-notebooks).

**Russian and English work by default.** For another supported language, tell Occular which one to expect:

```python
from occular import ocr

text = ocr("ukrainian.png", languages=["uk"])
print(text)
```

## A Ukrainian input and its text

The linked input is a synthetic Ukrainian request. With `languages=["uk"]`, the code above returns:

```text
Заява
Прошу надати відпустку з 12 березня.
Дата: 10.03.2026
```

Compare the spelling with the input shown in the real run below. Choosing a code routes recognition; it does not translate the text.

<details>
<summary>Open the real Jupyter run (all code visible)</summary>

![Read Ukrainian text: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-languages.png)

</details>

[Download notebook](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/Languages.ipynb) · [ukrainian.png](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/examples/ukrainian.png)


## Several languages on the page?

```python
from occular import ocr

text = ocr("mixed.png", languages=["ru", "kk"])
```

Occular tries to choose a language for each line. If you don't know the languages in advance, use `languages="auto"`.

**Give it the language when you know it.** Short lines and similar languages are harder to distinguish automatically.

## Supported languages

| Language | Code | Language | Code |
|---|---|---|---|
| Russian | `ru` | English | `en` |
| Bashkir | `ba` | Belarusian | `be` |
| Bulgarian | `bg` | Chuvash | `cv` |
| Kazakh | `kk` | Kyrgyz | `ky` |
| Macedonian | `mk` | Mongolian | `mn` |
| Serbian | `sr` | Tajik | `tg` |
| Tatar | `tt` | Ukrainian | `uk` |

The additional-language model reads Cyrillic script. A language code doesn't add every writing system that language may use.

From the terminal: `ocr document.png --lang uk`. Multiple CLI codes use commas: `--lang ru,kk`. In Python, use a list as shown above.
