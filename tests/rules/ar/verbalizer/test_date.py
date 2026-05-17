import pynini
import pytest
from pynumber_ar.rules.ar.verbalizer.date import DateVerbalizerFst

@pytest.fixture(scope="module")
def verbalizer_fst():
    return DateVerbalizerFst().fst

@pytest.mark.parametrize(
    "input_str, expected",
    [
        ('date { year: "١٩٩٩" }', "ألف وتسعمئة وتسعة وتسعون"),
        ('date { year: "٢٠٠٥" }', "ألفان وخمسة"),
    ]
)
def test_ar_date_verbalizer_positive(verbalizer_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ verbalizer_fst).string()
    assert output == expected

@pytest.mark.parametrize(
    "input_str",
    [
        'date { month: "٥" }',  
    ]
)
def test_ar_date_verbalizer_negative(verbalizer_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ verbalizer_fst).string()
