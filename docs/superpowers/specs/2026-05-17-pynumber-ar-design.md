# PyNumber-AR: Text Normalization Library Design Spec

## 1. Overview
PyNumber-AR is a Python library designed to convert written digit text into its spoken form (Text Normalization / TN). It follows the architecture popularized by libraries like WeTextProcessing and NeMo, relying on Finite State Transducers (FSTs) via the `pynini` library.

The library will initially support **Arabic** and **English**, handling a comprehensive set of numeric entities including cardinals, ordinals, dates, decimals, fractions, percentages, currency, time, and phone numbers.

## 2. Architecture & Data Flow
The library uses a standard two-pass FST architecture:

1. **Classifier:** Scans the input text, identifies numeric entities, tags them with their type, and parses them into structured components.
   - Example: `"$5.50"` -> `tokens { currency { integer_part: "5" fractional_part: "50" currency: "USD" } }`
2. **Verbalizer:** Takes the structured tokens from the classifier and applies language-specific rules to generate the spoken text.
   - Example: `tokens { currency {...} }` -> `"five dollars and fifty cents"`

Data flow: `Input String` -> `Classifier FST` -> `Verbalizer FST` -> `Output String`.

## 3. Directory Structure
The codebase will be organized by language and then by entity type, separating the classification and verbalization steps.

```text
pynumber_ar/
├── pynumber_ar/
│   ├── __init__.py
│   ├── engine.py              # Core TN runner
│   └── rules/
│       ├── en/
│       │   ├── classifier/
│       │   │   ├── cardinal.py
│       │   │   ├── decimal.py
│       │   │   └── ...
│       │   └── verbalizer/
│       │       ├── cardinal.py
│       │       ├── decimal.py
│       │       └── ...
│       └── ar/
│           ├── classifier/
│           │   └── ...
│           └── verbalizer/
│               └── ...
├── tests/
├── docs/
├── setup.py
└── requirements.txt
```

## 4. Components

### `engine.py` (Core Runner)
- Responsible for compiling and caching the FST graphs.
- Exposes the main API `normalize(text: str, lang: str) -> str`.
- Handles the pipelining between the classifier and verbalizer.

### Rules (`pynumber_ar/rules/<lang>/`)
- Inherit from a base graph class to allow modular construction.
- Each file (e.g., `cardinal.py`) defines specific FST grammar rules for identifying or speaking that specific numeric entity.
- The root of the `classifier` and `verbalizer` directories will compose these individual graphs into a single master graph.

## 5. Implementation Strategy
1. **Infrastructure setup:** Base FST classes, engine logic for composing rules, and testing utilities.
2. **English implementation:** Implement English as the baseline (Cardinals, Decimals, Currencies, etc.) to validate the architecture.
3. **Arabic implementation:** Replicate the structure for Arabic, implementing complex Arabic morphological and grammatical rules for numbers.
4. **Integration:** Hook up the high-level `normalize` API and ensure seamless operation.