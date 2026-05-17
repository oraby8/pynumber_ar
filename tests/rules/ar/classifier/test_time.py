import pynini
import pytest
from pynumber_ar.rules.ar.classifier.time import TimeFst

@pytest.fixture(scope="module")
def classifier_fst():
    classifier = TimeFst()
    return classifier.fst

@pytest.mark.parametrize("input_str,expected_output", [
    ("١٠:٣٠", 'time { hours: "١٠" minutes: "٣٠" }'),
    ("٠١:٠٥", 'time { hours: "٠١" minutes: "٠٥" }'),
    ("١٢:٠٠", 'time { hours: "١٢" minutes: "٠٠" }'),
    ("٢٣:٥٩", 'time { hours: "٢٣" minutes: "٥٩" }'),
])
def test_ar_time_classifier_positive(classifier_fst, input_str, expected_output):
    output = pynini.shortestpath(input_str @ classifier_fst).string()
    assert output == expected_output

@pytest.mark.parametrize("invalid_str", [
    "١٠:٦٠",
    "٢٤:٠٠",
    "٢٥:٣٠",
    "١:٥",
    "abc",
])
def test_ar_time_classifier_negative(classifier_fst, invalid_str):
    with pytest.raises(pynini.FstOpError):
        output = (invalid_str @ classifier_fst)
        pynini.shortestpath(output).string()
