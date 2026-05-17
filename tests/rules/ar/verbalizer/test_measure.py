import pynini
import pytest
from pynumber_ar.rules.ar.verbalizer.measure import MeasureVerbalizerFst

@pytest.fixture(scope="module")
def measure_fst():
    return MeasureVerbalizerFst().fst

@pytest.mark.parametrize(
    "input_str, expected",
    [
        ('measure { percent: "٥٠" }', "خمسون بالمئة"),
        ('measure { percent: "١٠٠" }', "مئة بالمئة"),
        ('measure { percent: "٠" }', "صفر بالمئة"),
    ]
)
def test_ar_measure_verbalizer_positive(measure_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ measure_fst).string()
    assert output == expected

@pytest.mark.parametrize(
    "input_str",
    [
        ('measure { invalid: "٥٠" }'),
    ]
)
def test_ar_measure_verbalizer_negative(measure_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ measure_fst).string()
