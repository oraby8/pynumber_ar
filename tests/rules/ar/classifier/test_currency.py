import pynini
import pytest
from pynumber_ar.rules.ar.classifier.currency import CurrencyFst

@pytest.fixture(scope="module")
def classifier_fst():
    classifier = CurrencyFst()
    return classifier.fst

@pytest.mark.parametrize("input_str,expected_output", [
    ("٥$", 'currency { integer_part: "٥" currency: "$" }'),
    ("٥٠ درهم", 'currency { integer_part: "٥٠" currency: "درهم" }'),
    ("٥.٥٠$", 'currency { integer_part: "٥" fractional_part: "٥٠" currency: "$" }'),
    ("٥٫٥٠$", 'currency { integer_part: "٥" fractional_part: "٥٠" currency: "$" }'),
    ("٥,٥٠$", 'currency { integer_part: "٥" fractional_part: "٥٠" currency: "$" }'),
    ("٥٠.٧٥ درهم", 'currency { integer_part: "٥٠" fractional_part: "٧٥" currency: "درهم" }'),
])
def test_ar_currency_classifier_positive(classifier_fst, input_str, expected_output):
    output = pynini.shortestpath(input_str @ classifier_fst).string()
    assert output == expected_output

@pytest.mark.parametrize("invalid_str", [
    "٥",
    "$",
    "$٥",
    "abc$",
])
def test_ar_currency_classifier_negative(classifier_fst, invalid_str):
    with pytest.raises(pynini.FstOpError):
        output = (invalid_str @ classifier_fst)
        pynini.shortestpath(output).string()
