from pynumber_ar.engine import normalize

def test_engine_normalize_en():
    assert normalize("5", lang="en") == "five"

def test_engine_unsupported_language():
    # 'fr' is not implemented yet, so it should return the original text
    assert normalize("5", lang="fr") == "5"

def test_engine_normalize_ar():
    assert normalize("٥", lang="ar") == "خمسة"

def test_engine_fallback_on_failure():
    # If the text cannot be normalized by the verbalizer, it should return the original text.
    # Currently, our FST only handles single digits 0-9 explicitly. "10" will fail to compose through to verbalizer.
    assert normalize("10", lang="en") == "10"
