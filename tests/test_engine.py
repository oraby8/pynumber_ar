from pynumber_ar.engine import normalize

def test_engine_normalize_en():
    assert normalize("5", lang="en") == "five"
