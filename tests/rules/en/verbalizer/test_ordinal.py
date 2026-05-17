import pytest
import pynini
from pynumber_ar.rules.en.verbalizer.ordinal import OrdinalVerbalizerFst

@pytest.fixture
def ordinal_fst():
    return OrdinalVerbalizerFst().fst

@pytest.mark.parametrize("input_str, expected", [
    ('ordinal { integer: "1" }', "first"),
    ('ordinal { integer: "2" }', "second"),
    ('ordinal { integer: "3" }', "third"),
    ('ordinal { integer: "4" }', "fourth"),
])
def test_en_ordinal_verbalizer(ordinal_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ ordinal_fst).string()
    assert output == expected
