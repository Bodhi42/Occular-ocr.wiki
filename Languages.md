# Languages

The default Russian/English model is selected by leaving `languages=None`. Additional Cyrillic languages use a multilingual router and a separate recognition model family.

```python
from occular import ocr

ru_en = ocr("document.png")
ukrainian = ocr("ukrainian.png", languages=["uk"])
mixed = ocr("mixed.png", languages=["ru", "kk"])
automatic = ocr("unknown-language.png", languages="auto")
```

## Supported codes

| Code | Language | Code | Language |
|---|---|---|---|
| `ru` | Russian | `en` | English |
| `ba` | Bashkir | `be` | Belarusian |
| `bg` | Bulgarian | `cv` | Chuvash |
| `kk` | Kazakh | `ky` | Kyrgyz |
| `mk` | Macedonian | `mn` | Mongolian |
| `sr` | Serbian | `tg` | Tajik |
| `tt` | Tatar | `uk` | Ukrainian |

The additional-language model is for Cyrillic-script text. A language code does not imply support for every script that language can use. For example, do not assume that selecting Serbian enables a separate Latin-script Serbian model.

## Choose the narrowest language set you know

| Setting | What happens |
|---|---|
| `None` | Standard Russian/English recognizer |
| `["ru", "en"]` | Multilingual entry point takes its ru/en fast path |
| One additional Cyrillic language, e.g. `["uk"]` | Cyrillic recognizer and that language's configured decoding; no language-identification stage |
| Several languages | A preliminary recognition pass guides line-level language routing |
| `"auto"` | Routing across all supported languages |

Automatic routing can load more models and confuse short, numeric or closely related language samples. If you already know a page's language, specifying it removes an unnecessary decision.

Routing is per line, so a single line mixing languages is not equivalent to separately recognizing each word with its own language. The public detailed output does not promise a per-line language code: the internal router's language label is not part of the standard line schema.

## Models and language models

Additional recognition weights are downloaded on demand. Some languages use a per-language beam/LM configuration, while others use greedy decoding according to the packaged configuration. `lm=True` does not mean that every language uses an identical decoder or the Russian LM.

If a per-language LM cannot be loaded, the router warns and can decode those lines greedily. If language identification is unavailable, automatic routing cannot be relied on; set a known language explicitly and read the warning.

## CLI and common mistakes

```bash
ocr document.png --languages uk
ocr mixed.png --languages ru,kk
ocr unknown.png --languages auto
```

In Python, use a list for multiple languages: `languages=["ru", "kk"]`. A Python string `"ru,kk"` is not split like the CLI argument and is rejected as an unsupported code. Codes are normalized to lowercase; unknown codes raise `ValueError`.

Select the recognizer architecture independently with `recognizer="svtr_t"` or CLI `--model svtr_t`. Both supported architectures have ru/en and additional-Cyrillic variants.

## Implementation references

Published 0.5.1 source: [occular/multilingual.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/multilingual.py), [occular/__init__.py](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/__init__.py), [occular/cyr_decode_config.json](https://github.com/Bodhi42/Occular-ocr/blob/5dbd162a45ee562648d208df8cd62318ffdecffd/occular/cyr_decode_config.json).
