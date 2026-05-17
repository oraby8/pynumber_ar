import pynini
from pynumber_ar.graph_fst import GraphFst

class CardinalVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        digit_map = pynini.string_map([
            ("٠", "صفر"), ("١", "واحد"), ("٢", "اثنان"), ("٣", "ثلاثة"), ("٤", "أربعة"), 
            ("٥", "خمسة"), ("٦", "ستة"), ("٧", "سبعة"), ("٨", "ثمانية"), ("٩", "تسعة")
        ])
        
        delete_prefix = pynini.cross('cardinal { integer: "', "")
        delete_suffix = pynini.cross('" }', "")
        
        fst = delete_prefix + digit_map + delete_suffix
        self.fst = pynini.optimize(fst)
