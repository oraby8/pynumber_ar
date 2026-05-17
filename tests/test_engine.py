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
    assert normalize("1000000", lang="en") == "1000000"

def test_engine_ordinal_en():
    from pynumber_ar.engine import normalize
    assert normalize("1st", lang="en") == "first"
