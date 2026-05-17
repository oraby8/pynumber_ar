import pynini
from pynumber_ar.rules.en.classifier.cardinal import CardinalFst as EnCardinalClassifier
from pynumber_ar.rules.en.verbalizer.cardinal import CardinalVerbalizerFst as EnCardinalVerbalizer

def normalize(text: str, lang: str = "en") -> str:
    if lang == "en":
        classifier = EnCardinalClassifier().fst
        verbalizer = EnCardinalVerbalizer().fst
        
        # Compose text -> classifier -> verbalizer
        output_fst = pynini.escape(text) @ classifier @ verbalizer
        try:
            return pynini.shortestpath(output_fst).string()
        except pynini.FstOpError:
            return text  # Fallback if normalization fails
    return text
