import pynini

_fst_cache = {}

def _get_fsts(lang: str):
    if lang not in _fst_cache:
        if lang == "en":
            from pynumber_ar.rules.en.classifier.cardinal import CardinalFst as EnCardinalClassifier
            from pynumber_ar.rules.en.verbalizer.cardinal import CardinalVerbalizerFst as EnCardinalVerbalizer
            _fst_cache[lang] = {
                "classifier": EnCardinalClassifier().fst,
                "verbalizer": EnCardinalVerbalizer().fst
            }
        elif lang == "ar":
            from pynumber_ar.rules.ar.classifier.cardinal import CardinalFst as ArCardinalClassifier
            from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst as ArCardinalVerbalizer
            _fst_cache[lang] = {
                "classifier": ArCardinalClassifier().fst,
                "verbalizer": ArCardinalVerbalizer().fst
            }
        else:
            _fst_cache[lang] = None
    return _fst_cache[lang]

def normalize(text: str, lang: str = "en") -> str:
    fsts = _get_fsts(lang)
    if fsts:
        classifier = fsts["classifier"]
        verbalizer = fsts["verbalizer"]
        
        # Compose text -> classifier -> verbalizer
        output_fst = pynini.escape(text) @ classifier @ verbalizer
        try:
            return pynini.shortestpath(output_fst).string()
        except pynini.FstOpError:
            return text  # Fallback if normalization fails
    return text