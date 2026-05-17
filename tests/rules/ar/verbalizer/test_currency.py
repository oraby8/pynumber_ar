import pynini
import pytest
from pynumber_ar.rules.ar.verbalizer.currency import CurrencyVerbalizerFst

@pytest.fixture(scope="module")
def verbalizer_fst():
    return CurrencyVerbalizerFst().fst

@pytest.mark.parametrize(
    "input_str, expected",
    [
        ('currency { integer_part: "٥" currency: "$" }', "خمسة دولارات"),
        ('currency { integer_part: "٥٠" currency: "درهم" }', "خمسون درهما"),
        ('currency { integer_part: "٥" fractional_part: "٥٠" currency: "$" }', "خمسة دولارات وخمسون سنت"),
        ('currency { integer_part: "٥٠" fractional_part: "٧٥" currency: "درهم" }', "خمسون درهما وخمسة وسبعون فلس"),
    ]
)
def test_ar_currency_verbalizer_positive(verbalizer_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ verbalizer_fst).string()
    assert output == expected

@pytest.mark.parametrize(
    "input_str",
    [
        ('currency { invalid: "٥" }'),
    ]
)
def test_ar_currency_verbalizer_negative(verbalizer_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ verbalizer_fst).string()
