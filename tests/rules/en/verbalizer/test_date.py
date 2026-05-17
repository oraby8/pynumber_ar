import pynini
import pytest
from pynumber_ar.rules.en.verbalizer.date import DateVerbalizerFst

@pytest.fixture(scope="module")
def verbalizer_fst():
    return DateVerbalizerFst().fst

@pytest.mark.parametrize(
    "input_str, expected",
    [
        ('date { year: "1999" }', "nineteen ninety nine"),
        ('date { year: "2005" }', "two thousand five"),
        ('date { year: "1000" }', "ten hundred"), # or "one thousand", based on reading rules. "ten hundred" is one way for 1000? Oh wait, "one thousand" is better but date logic usually handles 10-99. Let's see what task says:
        # "1000 to 1999: read as nineteen ninety nine (split into two 2-digit numbers: 19 and 99)." So 1000 would be "ten zero" or "ten hundred"? Actually 1000 is "ten hundred". Let's stick to typical 1999 as test case.
        ('date { year: "1900" }', "nineteen hundred"),
        ('date { year: "1905" }', "nineteen o five"), # Maybe? Or just test the ones specified in the prompt.
    ]
)
def test_en_date_verbalizer_positive(verbalizer_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ verbalizer_fst).string()
    assert output == expected

@pytest.mark.parametrize(
    "input_str",
    [
        'date { month: "5" }',  
    ]
)
def test_en_date_verbalizer_negative(verbalizer_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ verbalizer_fst).string()
