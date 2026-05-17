import pynini
import pytest
from pynumber_ar.rules.ar.classifier.measure import MeasureFst

@pytest.fixture(scope="module")
def classifier_fst():
    classifier = MeasureFst()
    return classifier.fst

@pytest.mark.parametrize("input_str,expected_output", [
    ("٥٠%", 'measure { percent: "٥٠" }'),
    ("١٠٠%", 'measure { percent: "١٠٠" }'),
    ("٠%", 'measure { percent: "٠" }'),
    ("٥٠٪", 'measure { percent: "٥٠" }'),
    ("١٠٠٪", 'measure { percent: "١٠٠" }'),
    ("٠٪", 'measure { percent: "٠" }'),
])
def test_ar_measure_classifier_positive(classifier_fst, input_str, expected_output):
    output = pynini.shortestpath(input_str @ classifier_fst).string()
    assert output == expected_output

@pytest.mark.parametrize("invalid_str", [
    "٥٠",
    "%",
    "٪",
    "abc٪",
    "٥٠ ٪",
])
def test_ar_measure_classifier_negative(classifier_fst, invalid_str):
    with pytest.raises(pynini.FstOpError):
        output = (invalid_str @ classifier_fst)
        pynini.shortestpath(output).string()
