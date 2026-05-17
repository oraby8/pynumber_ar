import pynini
from pynumber_ar.graph_fst import GraphFst

class CardinalVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        # Very simple verbalizer for single digits to prove the architecture
        digit_map = pynini.string_map([
            ("0", "zero"), ("1", "one"), ("2", "two"), ("3", "three"), ("4", "four"), 
            ("5", "five"), ("6", "six"), ("7", "seven"), ("8", "eight"), ("9", "nine")
        ])
        
        delete_prefix = pynini.cross('cardinal { integer: "', "")
        delete_suffix = pynini.cross('" }', "")
        
        self.fst = pynini.optimize(delete_prefix + digit_map + delete_suffix)

