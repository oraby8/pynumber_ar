import pytest
import pynini
from pynumber_ar.rules.ar.classifier.decimal import DecimalFst

@pytest.fixture(scope="module")
def decimal_fst():
    classifier = DecimalFst()
    return classifier.fst

@pytest.mark.parametrize("input_str, expected", [
    ("٣.١٤", 'decimal { integer_part: "٣" fractional_part: "١٤" }'),
    ("٣،١٤", 'decimal { integer_part: "٣" fractional_part: "١٤" }'),
    ("٠.٥", 'decimal { integer_part: "٠" fractional_part: "٥" }'),
    ("١٠٠،٩٩", 'decimal { integer_part: "١٠٠" fractional_part: "٩٩" }')
])
def test_ar_decimal_classifier(decimal_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ decimal_fst).string()
    assert output == expected

@pytest.mark.parametrize("input_str", [
    ("٣"),
    (".١٤"),
    ("،١٤"),
    ("٣."),
    ("٣،"),
    ("abc"),
    ("123.45")
])
def test_ar_decimal_classifier_negative(decimal_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ decimal_fst).string()
