import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst

class DecimalVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        zero = pynini.cross("٠", "صفر")
        digits = pynini.string_map([
            ("١", "واحد"), ("٢", "اثنان"), ("٣", "ثلاثة"), ("٤", "أربعة"), 
            ("٥", "خمسة"), ("٦", "ستة"), ("٧", "سبعة"), ("٨", "ثمانية"), ("٩", "تسعة")
        ])
        
        any_digit_spoken = zero | digits
        
        delete_int_prefix = pynini.cross('decimal { integer_part: "', "")
        convert_point = pynini.cross('" fractional_part: "', " فاصلة ")
        delete_suffix = pynini.cross('" }', "")
        
        frac_digits = any_digit_spoken + pynini.closure(pynini.cross("", " ") + any_digit_spoken)
        
        int_part = CardinalVerbalizerFst().numbers_fst
        
        self.fst = pynini.optimize(delete_int_prefix + int_part + convert_point + frac_digits + delete_suffix)
