import pynini
from pynumber_ar.graph_fst import GraphFst

class CardinalFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        # Accept Arabic digits
        arabic_digits = "٠١٢٣٤٥٦٧٨٩"
        digit = pynini.union(*arabic_digits)
        integer = pynini.closure(digit, 1)
        
        prefix = pynini.cross("", 'cardinal { integer: "')
        suffix = pynini.cross("", '" }')
        
        self.fst = pynini.optimize(prefix + integer + suffix)
