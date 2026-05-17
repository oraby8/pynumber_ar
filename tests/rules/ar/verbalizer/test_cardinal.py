import pytest
import pynini
from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst

@pytest.mark.parametrize("input_str, expected", [
    ('cardinal { integer: "٠" }', "صفر"),
    ('cardinal { integer: "١" }', "واحد"),
    ('cardinal { integer: "٥" }', "خمسة"),
])
def test_ar_cardinal_verbalizer_positive(input_str, expected):
    verbalizer = CardinalVerbalizerFst()
    fst = verbalizer.fst
    
    output = pynini.shortestpath(input_str @ fst).string()
    assert output == expected

@pytest.mark.parametrize("input_str", [
    'cardinal { integer: "A" }',
    'decimal { integer: "٥" }',
])
def test_ar_cardinal_verbalizer_negative(input_str):
    verbalizer = CardinalVerbalizerFst()
    fst = verbalizer.fst
    
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ fst).string()

@pytest.mark.parametrize("input_str, expected", [
    ('cardinal { integer: "١٠" }', "عشرة"),
    ('cardinal { integer: "١١" }', "أحد عشر"),
    ('cardinal { integer: "١٥" }', "خمسة عشر"),
    ('cardinal { integer: "٢٠" }', "عشرون"),
    ('cardinal { integer: "٢١" }', "واحد وعشرون"),
    ('cardinal { integer: "٣٥" }', "خمسة وثلاثون"),
    ('cardinal { integer: "٩٩" }', "تسعة وتسعون"),
    ('cardinal { integer: "١٠٠" }', "مئة"),
    ('cardinal { integer: "١٠٥" }', "مئة وخمسة"),
    ('cardinal { integer: "٢٢١" }', "مئتان وواحد وعشرون"),
    ('cardinal { integer: "٩٩٩" }', "تسعمئة وتسعة وتسعون"),
    ('cardinal { integer: "١٠٠٠" }', "ألف"),
    ('cardinal { integer: "١٩٩٩" }', "ألف وتسعمئة وتسعة وتسعون"),
    ('cardinal { integer: "٢٠٠٥" }', "ألفان وخمسة"),
    ('cardinal { integer: "٣٠٠٠" }', "ثلاثة آلاف"),
    ('cardinal { integer: "٩٩٩٩" }', "تسعة آلاف وتسعمئة وتسعة وتسعون"),
])
def test_ar_cardinal_verbalizer_multidigit(input_str, expected):
    verbalizer = CardinalVerbalizerFst()
    fst = verbalizer.fst
    output = pynini.shortestpath(input_str @ fst).string()
    assert output == expected

