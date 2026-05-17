import pynini
from pynumber_ar.rules.en.classifier.cardinal import CardinalFst

def test_en_cardinal_classifier():
    classifier = CardinalFst()
    fst = classifier.fst
    
    # We want "123" to be tagged as tokens { cardinal { integer: "123" } }
    # For now, let's just make sure it accepts "123" and wraps it in a cardinal tag
    # In a full system we'd use complex token structures, but let's do a basic string tagging first.
    input_str = "123"
    expected_output = 'cardinal { integer: "123" }'
    
    output = pynini.shortestpath(input_str @ fst).string()
    assert output == expected_output
