import pytest
import pynini
from pynumber_ar.rules.ar.verbalizer.decimal import DecimalVerbalizerFst

@pytest.fixture(scope="module")
def decimal_fst():
    return DecimalVerbalizerFst().fst

@pytest.mark.parametrize("input_str, expected", [
    ('decimal { integer_part: "٣" fractional_part: "١٤" }', "ثلاثة فاصلة واحد أربعة"),
    ('decimal { integer_part: "٠" fractional_part: "٥" }', "صفر فاصلة خمسة"),
    ('decimal { integer_part: "١٢" fractional_part: "٣٤" }', "اثنا عشر فاصلة ثلاثة أربعة"),
])
def test_ar_decimal_verbalizer_positive(decimal_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ decimal_fst).string()
    assert output == expected
    
@pytest.mark.parametrize("input_str", [
    ('decimal { integer_part: "A" fractional_part: "١٤" }'),
    ('cardinal { integer: "٥" }'),
])
def test_ar_decimal_verbalizer_negative(decimal_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ decimal_fst).string()
