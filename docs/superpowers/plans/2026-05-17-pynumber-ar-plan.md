# PyNumber-AR Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a Python library using pynini FSTs to convert written digit text into spoken form (Text Normalization) for Arabic and English.

**Architecture:** Two-pass FST architecture: Classifier (tags and parses entities) -> Verbalizer (generates spoken text).

**Tech Stack:** Python, `pynini`, `pytest`.

---

### Task 1: Project Setup and Base Graph Class

**Files:**
- Create: `pynumber_ar/__init__.py`
- Create: `pynumber_ar/graph_fst.py`
- Create: `tests/__init__.py`
- Create: `tests/test_graph_fst.py`
- Create: `requirements.txt`

- [ ] **Step 1: Write requirements.txt**

```text
pynini
pytest
```

- [ ] **Step 2: Write the failing test for base GraphFst**

```python
# tests/test_graph_fst.py
import pytest
from pynumber_ar.graph_fst import GraphFst

def test_graph_fst_initialization():
    fst = GraphFst()
    assert hasattr(fst, "fst")
```

- [ ] **Step 3: Run test to verify it fails**

Run: `pytest tests/test_graph_fst.py -v`
Expected: FAIL with "ModuleNotFoundError" or "ImportError"

- [ ] **Step 4: Write minimal implementation**

```python
# pynumber_ar/__init__.py
# Empty file
```

```python
# pynumber_ar/graph_fst.py
class GraphFst:
    def __init__(self):
        self._fst = None

    @property
    def fst(self):
        return self._fst
        
    @fst.setter
    def fst(self, fst_graph):
        self._fst = fst_graph
```

- [ ] **Step 5: Run test to verify it passes**

Run: `pytest tests/test_graph_fst.py -v`
Expected: PASS

- [ ] **Step 6: Commit**

```bash
git add requirements.txt pynumber_ar/__init__.py pynumber_ar/graph_fst.py tests/__init__.py tests/test_graph_fst.py
git commit -m "feat: project setup and base GraphFst class"
```

### Task 2: English Cardinal Classifier FST

**Files:**
- Create: `pynumber_ar/rules/en/classifier/cardinal.py`
- Create: `tests/rules/en/classifier/test_cardinal.py`

- [ ] **Step 1: Write the failing test**

```python
# tests/rules/en/classifier/test_cardinal.py
import pynini
from pynumber_ar.rules.en.classifier.cardinal import CardinalFst

def test_en_cardinal_classifier():
    classifier = CardinalFst()
    fst = classifier.fst
    
    # We want "123" to be tagged as tokens { cardinal { integer: "123" } }
    # For now, let's just make sure it accepts "123" and wraps it in a cardinal tag
    # In a full system we'd use complex token structures, but let's do a basic string tagging first.
    input_str = "123"
    expected_output = 'cardinal { integer: "123" }'
    
    output = pynini.shortestpath(input_str @ fst).string()
    assert output == expected_output
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/rules/en/classifier/test_cardinal.py -v`
Expected: FAIL with "ModuleNotFoundError"

- [ ] **Step 3: Write minimal implementation**

```python
# pynumber_ar/rules/en/classifier/cardinal.py
import pynini
from pynumber_ar.graph_fst import GraphFst

class CardinalFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        # Accept any sequence of digits
        digit = pynini.union(*"0123456789")
        integer = pynini.closure(digit, 1)
        
        # Tag it with cardinal { integer: "..." }
        prefix = pynini.cross("", 'cardinal { integer: "')
        suffix = pynini.cross("", '" }')
        
        self.fst = prefix + integer + suffix
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/rules/en/classifier/test_cardinal.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add pynumber_ar/rules/en/classifier/cardinal.py tests/rules/en/classifier/test_cardinal.py
git commit -m "feat: english cardinal classifier"
```

### Task 3: English Cardinal Verbalizer FST

**Files:**
- Create: `pynumber_ar/rules/en/verbalizer/cardinal.py`
- Create: `tests/rules/en/verbalizer/test_cardinal.py`

- [ ] **Step 1: Write the failing test**

```python
# tests/rules/en/verbalizer/test_cardinal.py
import pynini
from pynumber_ar.rules.en.verbalizer.cardinal import CardinalVerbalizerFst

def test_en_cardinal_verbalizer():
    verbalizer = CardinalVerbalizerFst()
    fst = verbalizer.fst
    
    # Very basic test for one digit
    input_str = 'cardinal { integer: "5" }'
    expected_output = "five"
    
    output = pynini.shortestpath(input_str @ fst).string()
    assert output == expected_output
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/rules/en/verbalizer/test_cardinal.py -v`
Expected: FAIL

- [ ] **Step 3: Write minimal implementation**

```python
# pynumber_ar/rules/en/verbalizer/cardinal.py
import pynini
from pynumber_ar.graph_fst import GraphFst

class CardinalVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        # Very simple verbalizer for single digits to prove the architecture
        digit_map = pynini.string_map([
            ("1", "one"), ("2", "two"), ("3", "three"), ("4", "four"), 
            ("5", "five"), ("6", "six"), ("7", "seven"), ("8", "eight"), ("9", "nine")
        ])
        
        delete_prefix = pynini.cross('cardinal { integer: "', "")
        delete_suffix = pynini.cross('" }', "")
        
        self.fst = delete_prefix + digit_map + delete_suffix
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/rules/en/verbalizer/test_cardinal.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add pynumber_ar/rules/en/verbalizer/cardinal.py tests/rules/en/verbalizer/test_cardinal.py
git commit -m "feat: english cardinal verbalizer basic mapping"
```

### Task 4: Core Engine Integration

**Files:**
- Create: `pynumber_ar/engine.py`
- Create: `tests/test_engine.py`

- [ ] **Step 1: Write the failing test**

```python
# tests/test_engine.py
from pynumber_ar.engine import normalize

def test_engine_normalize_en():
    assert normalize("5", lang="en") == "five"
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_engine.py -v`
Expected: FAIL with "ImportError"

- [ ] **Step 3: Write minimal implementation**

```python
# pynumber_ar/engine.py
import pynini
from pynumber_ar.rules.en.classifier.cardinal import CardinalFst as EnCardinalClassifier
from pynumber_ar.rules.en.verbalizer.cardinal import CardinalVerbalizerFst as EnCardinalVerbalizer

def normalize(text: str, lang: str = "en") -> str:
    if lang == "en":
        classifier = EnCardinalClassifier().fst
        verbalizer = EnCardinalVerbalizer().fst
        
        # Compose text -> classifier -> verbalizer
        output_fst = pynini.escape(text) @ classifier @ verbalizer
        try:
            return pynini.shortestpath(output_fst).string()
        except pynini.FstOpError:
            return text  # Fallback if normalization fails
    return text
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_engine.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add pynumber_ar/engine.py tests/test_engine.py
git commit -m "feat: core TN engine integration"
```

### Task 5: Arabic Cardinal Classifier FST

**Files:**
- Create: `pynumber_ar/rules/ar/classifier/cardinal.py`
- Create: `tests/rules/ar/classifier/test_cardinal.py`

- [ ] **Step 1: Write the failing test**

```python
# tests/rules/ar/classifier/test_cardinal.py
import pynini
from pynumber_ar.rules.ar.classifier.cardinal import CardinalFst

def test_ar_cardinal_classifier():
    classifier = CardinalFst()
    fst = classifier.fst
    
    input_str = "١٢٣" # Arabic digits
    expected_output = 'cardinal { integer: "١٢٣" }'
    
    output = pynini.shortestpath(input_str @ fst).string()
    assert output == expected_output
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/rules/ar/classifier/test_cardinal.py -v`
Expected: FAIL with "ModuleNotFoundError"

- [ ] **Step 3: Write minimal implementation**

```python
# pynumber_ar/rules/ar/classifier/cardinal.py
import pynini
from pynumber_ar.graph_fst import GraphFst

class CardinalFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        # Accept Arabic digits
        arabic_digits = "٠١٢٣٤٥٦٧٨٩"
        digit = pynini.union(*arabic_digits)
        integer = pynini.closure(digit, 1)
        
        prefix = pynini.cross("", 'cardinal { integer: "')
        suffix = pynini.cross("", '" }')
        
        self.fst = prefix + integer + suffix
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/rules/ar/classifier/test_cardinal.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add pynumber_ar/rules/ar/classifier/cardinal.py tests/rules/ar/classifier/test_cardinal.py
git commit -m "feat: arabic cardinal classifier"
```

### Task 6: Arabic Cardinal Verbalizer FST

**Files:**
- Create: `pynumber_ar/rules/ar/verbalizer/cardinal.py`
- Create: `tests/rules/ar/verbalizer/test_cardinal.py`

- [ ] **Step 1: Write the failing test**

```python
# tests/rules/ar/verbalizer/test_cardinal.py
import pynini
from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst

def test_ar_cardinal_verbalizer():
    verbalizer = CardinalVerbalizerFst()
    fst = verbalizer.fst
    
    # 5 in arabic digits -> خمسة
    input_str = 'cardinal { integer: "٥" }'
    expected_output = "خمسة"
    
    output = pynini.shortestpath(input_str @ fst).string()
    assert output == expected_output
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/rules/ar/verbalizer/test_cardinal.py -v`
Expected: FAIL

- [ ] **Step 3: Write minimal implementation**

```python
# pynumber_ar/rules/ar/verbalizer/cardinal.py
import pynini
from pynumber_ar.graph_fst import GraphFst

class CardinalVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        digit_map = pynini.string_map([
            ("١", "واحد"), ("٢", "اثنان"), ("٣", "ثلاثة"), ("٤", "أربعة"), 
            ("٥", "خمسة"), ("٦", "ستة"), ("٧", "سبعة"), ("٨", "ثمانية"), ("٩", "تسعة")
        ])
        
        delete_prefix = pynini.cross('cardinal { integer: "', "")
        delete_suffix = pynini.cross('" }', "")
        
        self.fst = delete_prefix + digit_map + delete_suffix
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/rules/ar/verbalizer/test_cardinal.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add pynumber_ar/rules/ar/verbalizer/cardinal.py tests/rules/ar/verbalizer/test_cardinal.py
git commit -m "feat: arabic cardinal verbalizer"
```

### Task 7: Engine Integration for Arabic

**Files:**
- Modify: `pynumber_ar/engine.py`
- Modify: `tests/test_engine.py`

- [ ] **Step 1: Write the failing test**

```python
# tests/test_engine.py
import pytest
from pynumber_ar.engine import normalize

# existing tests...

def test_engine_normalize_ar():
    assert normalize("٥", lang="ar") == "خمسة"
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_engine.py -v`
Expected: FAIL for test_engine_normalize_ar

- [ ] **Step 3: Write minimal implementation**

```python
# pynumber_ar/engine.py
import pynini
from pynumber_ar.rules.en.classifier.cardinal import CardinalFst as EnCardinalClassifier
from pynumber_ar.rules.en.verbalizer.cardinal import CardinalVerbalizerFst as EnCardinalVerbalizer
from pynumber_ar.rules.ar.classifier.cardinal import CardinalFst as ArCardinalClassifier
from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst as ArCardinalVerbalizer

def normalize(text: str, lang: str = "en") -> str:
    if lang == "en":
        classifier = EnCardinalClassifier().fst
        verbalizer = EnCardinalVerbalizer().fst
    elif lang == "ar":
        classifier = ArCardinalClassifier().fst
        verbalizer = ArCardinalVerbalizer().fst
    else:
        return text
        
    output_fst = pynini.escape(text) @ classifier @ verbalizer
    try:
        return pynini.shortestpath(output_fst).string()
    except pynini.FstOpError:
        return text
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_engine.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add pynumber_ar/engine.py tests/test_engine.py
git commit -m "feat: engine support for arabic"
```