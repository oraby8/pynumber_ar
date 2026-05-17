# pynumber-ar

Convert written numbers in Arabic and English text into spoken forms suitable for **text-to-speech (TTS)**. Built with [Pynini](https://www.opengrm.org/twiki/bin/view/GRM/Pynini) weighted finite-state transducers (classify → verbalize).

## Features

- **Arabic** with dialect support: Egyptian (`egy`), UAE (`uae`), Saudi (`sau`)
- **English** cardinal, ordinal, decimal, currency, measure, time, and date
- Sentence-level normalization (numbers inside running text)
- Thousands separators (`275,000`), percentages, times (`8:15`, `6:45`), dates, phone/order IDs, and more

## Installation

From PyPI (when published):

```bash
pip install pynumber-ar
```

From source:

```bash
git clone <repository-url>
cd pynumber_ar
pip install -e .
```

With development dependencies:

```bash
pip install -e ".[dev]"
```

**Requirements:** Python 3.10+ and `pynini` (OpenGrm).

## Quick start

```python
from pynumber_ar import normalize

# English
normalize("I have 5 apples", lang="en")
# → "I have five apples"

# Arabic (default dialect: Egyptian)
normalize("عندي 15 دقيقة", lang="ar")
# → "عندي خمستاشر دقيقة"

# Gulf dialects
normalize("عندي 15 دقيقة", lang="ar", dialect="uae")
# → "عندي خمسطعش دقيقة"

normalize("نسبة النجاح 99%", lang="ar", dialect="sau")
# → "نسبة النجاح تسعة وتسعين بالمية"
```

## Dialects

| Code | Region | Aliases |
|------|--------|---------|
| `egy` | Egyptian | `eg`, `egypt`, `egyptian` |
| `uae` | UAE / Gulf | `ae`, `emirates`, `gulf` |
| `sau` | Saudi | `sa`, `ksa`, `saudi` |

```python
from pynumber_ar import SUPPORTED_DIALECTS, normalize_dialect

normalize_dialect("ksa")   # → "sau"
# SUPPORTED_DIALECTS → frozenset({"egy", "uae", "sau"})
```

## API

### `normalize(text, lang="en", dialect="egy")`

Normalize all numbers in `text` for the given language and dialect.

- **`lang`**: `"en"` or `"ar"`
- **`dialect`**: `"egy"`, `"uae"`, or `"sau"` (Arabic only; ignored for English)

Returns the normalized string. On failure, returns the original text unchanged.

### `TextNormalizer(lang="en", dialect="egy")`

Reusable normalizer instance (FSTs are built once and cached per `(lang, dialect)`).

```python
from pynumber_ar import TextNormalizer

normalizer = TextNormalizer(lang="ar", dialect="egy")
normalizer.normalize("كسبنا 48,500 درهم")
# → "كسبنا تمانية وأربعين ألف وخمسمية درهم"
```

## Supported patterns (Arabic)

| Type | Example input | Egyptian output (sample) |
|------|---------------|---------------------------|
| Cardinal | `103 طلب` | `مية وتلاتة طلب` |
| Currency | `1,250 جنيه` | `ألف ومتين وخمسين جنيه` |
| Percent | `99%` | `تسعة وتسعين في المية` |
| Time | `8:15` | `تمانية وربع` |
| Measure | `2.5 طن` | `اتنين ونص طن` |
| Decimal | `39.5 درجة` | `تسعة وتلاتين فاصلة خمسة درجة` |
| Date / year | `2026` | `ألفين وستة وعشرين` |
| Leading zeros | `0045` | `صفر صفر خمسة وأربعين` |

Gulf dialects use different spoken forms for the same digits (e.g. `خمسطعش` vs `خمستاشر`, `بالمية` vs `في المية`).

## Development

```bash
pip install -e ".[dev]"
pytest
```

Demo script:

```bash
python demo.py
```

## Project layout

```
pynumber_ar/
├── engine.py          # TextNormalizer + normalize()
├── dialects.py        # Dialect codes and aliases
├── digits.py          # Digit / thousands preprocessing
└── rules/
    ├── ar/            # Arabic classifiers & verbalizers
    └── en/            # English classifiers & verbalizers
tests/
```

## License

MIT
