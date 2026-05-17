import pytest
import pynini
from pynumber_ar.rules.ar.verbalizer.ordinal import OrdinalVerbalizerFst

@pytest.fixture(scope="module")
def ordinal_fst():
    return OrdinalVerbalizerFst().fst

@pytest.mark.parametrize("input_str, expected", [
    ('ordinal { integer: "١" }', "الأول"),
    ('ordinal { integer: "٢" }', "الثاني"),
    ('ordinal { integer: "٣" }', "الثالث"),
    ('ordinal { integer: "٤" }', "الرابع"),
    ('ordinal { integer: "٥" }', "الخامس"),
    ('ordinal { integer: "٦" }', "السادس"),
    ('ordinal { integer: "٧" }', "السابع"),
    ('ordinal { integer: "٨" }', "الثامن"),
    ('ordinal { integer: "٩" }', "التاسع"),
])
def test_ar_ordinal_verbalizer_positive(ordinal_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ ordinal_fst).string()
    assert output == expected

@pytest.mark.parametrize("input_str", [
    'ordinal { integer: "A" }',
    'decimal { integer: "٥" }',
    'ordinal { integer: "1" }',
])
def test_ar_ordinal_verbalizer_negative(ordinal_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ ordinal_fst).string()
