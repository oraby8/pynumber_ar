import pynini
import pytest
from pynumber_ar.rules.ar.classifier.date import DateFst

@pytest.fixture(scope="module")
def classifier_fst():
    classifier = DateFst()
    return classifier.fst

@pytest.mark.parametrize("input_str,expected_output", [
    ("١٩٩٩", 'date { year: "١٩٩٩" }'),
    ("٢٠٠٥", 'date { year: "٢٠٠٥" }'),
    ("٢٠٢٣", 'date { year: "٢٠٢٣" }'),
    ("١٠٠٠", 'date { year: "١٠٠٠" }'),
])
def test_ar_date_classifier_positive(classifier_fst, input_str, expected_output):
    output = pynini.shortestpath(input_str @ classifier_fst).string()
    assert output == expected_output

@pytest.mark.parametrize("invalid_str", [
    "abc",
    "",
    "١٢٣",    # Too short
    "١٢٣٤٥",  # Too long
])
def test_ar_date_classifier_negative(classifier_fst, invalid_str):
    with pytest.raises(pynini.FstOpError):
        output = (invalid_str @ classifier_fst)
        pynini.shortestpath(output).string()
