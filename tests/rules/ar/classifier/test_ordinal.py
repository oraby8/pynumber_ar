import pytest
import pynini
from pynumber_ar.rules.ar.classifier.ordinal import OrdinalFst

@pytest.fixture(scope="module")
def ordinal_fst():
    return OrdinalFst().fst

@pytest.mark.parametrize("input_str, expected_output", [
    ("الـ ١", 'ordinal { integer: "١" }'),
    ("الـ ٢", 'ordinal { integer: "٢" }'),
    ("الـ ٣", 'ordinal { integer: "٣" }'),
    ("الـ ٤", 'ordinal { integer: "٤" }'),
    ("الـ ٥", 'ordinal { integer: "٥" }'),
    ("الـ ٦", 'ordinal { integer: "٦" }'),
    ("الـ ٧", 'ordinal { integer: "٧" }'),
    ("الـ ٨", 'ordinal { integer: "٨" }'),
    ("الـ ٩", 'ordinal { integer: "٩" }'),
])
def test_ar_ordinal_classifier_positive(ordinal_fst, input_str, expected_output):
    output = pynini.shortestpath(input_str @ ordinal_fst).string()
    assert output == expected_output

@pytest.mark.parametrize("input_str", [
    "abc",
    "الـ ١a",
    " ١ ",
    "1",
    "الـ 1",
])
def test_ar_ordinal_classifier_negative(ordinal_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ ordinal_fst).string()
