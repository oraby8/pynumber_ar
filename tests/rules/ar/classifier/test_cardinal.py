import pytest
import pynini
from pynumber_ar.rules.ar.classifier.cardinal import CardinalFst

@pytest.fixture(scope="module")
def cardinal_fst():
    return CardinalFst().fst

@pytest.mark.parametrize("input_str, expected_output", [
    ("١٢٣", 'cardinal { integer: "١٢٣" }'),
    ("٠", 'cardinal { integer: "٠" }'),
    ("٩٨٧٦٥٤٣٢١٠", 'cardinal { integer: "٩٨٧٦٥٤٣٢١٠" }'),
])
def test_ar_cardinal_classifier_positive(cardinal_fst, input_str, expected_output):
    output = pynini.shortestpath(input_str @ cardinal_fst).string()
    assert output == expected_output

@pytest.mark.parametrize("input_str", [
    "abc",
    "١٢٣a",
    " ٠ ",
    "123",
])
def test_ar_cardinal_classifier_negative(cardinal_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ cardinal_fst).string()
