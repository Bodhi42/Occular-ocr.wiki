# Choose a language

**Russian and English work by default.** For another supported language, tell Occular which one to expect:

```python
from occular import ocr

text = ocr("ukrainian.png", languages=["uk"])
print(text)
```

## A Ukrainian input and its text

The image and returned text are shown in ordinary notebook outputs.

![Read Ukrainian text: all notebook code and actual output](https://raw.githubusercontent.com/wiki/Bodhi42/Occular-ocr/images/notebook-languages.png)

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
