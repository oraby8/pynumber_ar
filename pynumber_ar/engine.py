from pynumber_ar.rules.en.classifier.cardinal import CardinalFst as EnCardinalClassifier
from pynumber_ar.rules.en.verbalizer.cardinal import CardinalVerbalizerFst as EnCardinalVerbalizer
from pynumber_ar.rules.en.classifier.ordinal import OrdinalFst as EnOrdinalClassifier
from pynumber_ar.rules.en.verbalizer.ordinal import OrdinalVerbalizerFst as EnOrdinalVerbalizer

from pynumber_ar.rules.ar.classifier.cardinal import CardinalFst as ArCardinalClassifier
from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst as ArCardinalVerbalizer

# Keep the _fst_cache pattern we added in Phase 1
_fst_cache = {}

class TextNormalizer:
    def __init__(self, lang: str = "en"):
        self.lang = lang
        self.classifier = None
        self.verbalizer = None
        self._load_fsts()
        
    def _load_fsts(self):
        import pynini
        if self.lang == "en":
            class_fst = EnCardinalClassifier().fst | EnOrdinalClassifier().fst
            verb_fst = EnCardinalVerbalizer().fst | EnOrdinalVerbalizer().fst
            self.classifier = pynini.optimize(class_fst)
            self.verbalizer = pynini.optimize(verb_fst)
        elif self.lang == "ar":
            # For now just cardinal
            class_fst = ArCardinalClassifier().fst
            verb_fst = ArCardinalVerbalizer().fst
            self.classifier = pynini.optimize(class_fst)
            self.verbalizer = pynini.optimize(verb_fst)

    def normalize(self, text: str) -> str:
        if not self.classifier or not self.verbalizer:
            return text
            
        import pynini
        # Simple composition
        output_fst = pynini.escape(text) @ self.classifier @ self.verbalizer
        try:
            return pynini.shortestpath(output_fst).string()
        except pynini.FstOpError:
            return text

_default_normalizers = {}
def normalize(text: str, lang: str = "en") -> str:
    if lang not in _default_normalizers:
        _default_normalizers[lang] = TextNormalizer(lang=lang)
    return _default_normalizers[lang].normalize(text)
