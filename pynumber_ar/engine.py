import pynini
import logging

logger = logging.getLogger(__name__)


class TextNormalizer:
    def __init__(self, lang: str = "en"):
        self.lang = lang
        self.classifier = None
        self.verbalizer = None
        self._load_fsts()
        
    def _load_fsts(self):
        if self.lang == "en":
            from pynumber_ar.rules.en.classifier.cardinal import CardinalFst as EnCardinalClassifier
            from pynumber_ar.rules.en.verbalizer.cardinal import CardinalVerbalizerFst as EnCardinalVerbalizer
            from pynumber_ar.rules.en.classifier.ordinal import OrdinalFst as EnOrdinalClassifier
            from pynumber_ar.rules.en.verbalizer.ordinal import OrdinalVerbalizerFst as EnOrdinalVerbalizer
            
            class_fst = EnCardinalClassifier().fst | EnOrdinalClassifier().fst
            verb_fst = EnCardinalVerbalizer().fst | EnOrdinalVerbalizer().fst
            self.classifier = pynini.optimize(class_fst)
            self.verbalizer = pynini.optimize(verb_fst)
        elif self.lang == "ar":
            from pynumber_ar.rules.ar.classifier.cardinal import CardinalFst as ArCardinalClassifier
            from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst as ArCardinalVerbalizer
            
            # For now just cardinal
            class_fst = ArCardinalClassifier().fst
            verb_fst = ArCardinalVerbalizer().fst
            self.classifier = pynini.optimize(class_fst)
            self.verbalizer = pynini.optimize(verb_fst)

    def normalize(self, text: str) -> str:
        if not self.classifier or not self.verbalizer:
            return text
            
        # Simple composition
        output_fst = pynini.escape(text) @ self.classifier @ self.verbalizer
        try:
            return pynini.shortestpath(output_fst).string()
        except pynini.FstOpError as e:
            logger.debug(f"Failed to normalize token '{text}' for lang '{self.lang}': {e}")
            return text

_default_normalizers = {}
def normalize(text: str, lang: str = "en") -> str:
    if lang not in _default_normalizers:
        _default_normalizers[lang] = TextNormalizer(lang=lang)
    return _default_normalizers[lang].normalize(text)
