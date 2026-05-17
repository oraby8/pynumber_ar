import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst

class DateVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        cardinal = CardinalVerbalizerFst()
        numbers_fst = cardinal.numbers_fst
        
        delete_prefix = pynini.cross('date { year: "', "")
        delete_suffix = pynini.cross('" }', "")
        
        self.fst = pynini.optimize(delete_prefix + numbers_fst + delete_suffix)
