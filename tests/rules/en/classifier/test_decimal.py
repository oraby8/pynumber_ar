import pytest
import pynini
from pynumber_ar.rules.en.classifier.decimal import DecimalFst

@pytest.fixture
def decimal_fst():
    classifier = DecimalFst()
    return classifier.fst

@pytest.mark.parametrize("input_str, expected", [
    ("3.14", 'decimal { integer_part: "3" fractional_part: "14" }'),
    ("0.5", 'decimal { integer_part: "0" fractional_part: "5" }'),
    ("100.99", 'decimal { integer_part: "100" fractional_part: "99" }')
])
def test_en_decimal_classifier(decimal_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ decimal_fst).string()
    assert output == expected
