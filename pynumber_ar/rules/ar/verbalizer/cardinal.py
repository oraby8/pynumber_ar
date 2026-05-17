import pynini
from pynumber_ar.graph_fst import GraphFst

class CardinalVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        zero = pynini.cross("٠", "صفر")
        digits = pynini.string_map([
            ("١", "واحد"), ("٢", "اثنان"), ("٣", "ثلاثة"), ("٤", "أربعة"), 
            ("٥", "خمسة"), ("٦", "ستة"), ("٧", "سبعة"), ("٨", "ثمانية"), ("٩", "تسعة")
        ])
        
        # 10
        ten = pynini.cross("١٠", "عشرة")
        
        # 11-19
        teens = pynini.string_map([
            ("١١", "أحد عشر"), ("١٢", "اثنا عشر"), ("١٣", "ثلاثة عشر"), 
            ("١٤", "أربعة عشر"), ("١٥", "خمسة عشر"), ("١٦", "ستة عشر"), 
            ("١٧", "سبعة عشر"), ("١٨", "ثمانية عشر"), ("١٩", "تسعة عشر")
        ])
        
        # 20-90
        ties = pynini.string_map([
            ("٢", "عشرون"), ("٣", "ثلاثون"), ("٤", "أربعون"), ("٥", "خمسون"),
            ("٦", "ستون"), ("٧", "سبعون"), ("٨", "ثمانون"), ("٩", "تسعون")
        ])
        
        # Arabic constructs numbers backwards: 21 is "one and twenty"
        # Since pynini processes left-to-right and 21 is written with '2' then '1',
        # we generate the mapping explicitly for 21-99 to swap the output order.
        ties_list = [
            ("٢", "عشرون"), ("٣", "ثلاثون"), ("٤", "أربعون"), ("٥", "خمسون"),
            ("٦", "ستون"), ("٧", "سبعون"), ("٨", "ثمانون"), ("٩", "تسعون")
        ]
        digits_list = [
            ("١", "واحد"), ("٢", "اثنان"), ("٣", "ثلاثة"), ("٤", "أربعة"), 
            ("٥", "خمسة"), ("٦", "ستة"), ("٧", "سبعة"), ("٨", "ثمانية"), ("٩", "تسعة")
        ]
        digits_and_ties_map = []
        for t_k, t_v in ties_list:
            for d_k, d_v in digits_list:
                digits_and_ties_map.append((t_k + d_k, d_v + " و" + t_v))
        digits_and_ties = pynini.string_map(digits_and_ties_map)
        
        two_digit = ten | teens | digits_and_ties | (ties + pynini.cross("٠", ""))
        
        up_to_99 = zero | digits | two_digit
        
        # Hundreds (Simplified for proof-of-concept)
        hundreds_map = pynini.string_map([
            ("١", "مئة"), ("٢", "مئتان"), ("٣", "ثلاثمئة"), ("٤", "أربعمئة"),
            ("٥", "خمسمئة"), ("٦", "ستمئة"), ("٧", "سبعمئة"), ("٨", "ثمانمئة"), ("٩", "تسعمئة")
        ])
        
        hundreds_only = hundreds_map + pynini.cross("٠٠", "")
        # For "105": "مئة" + " و" + "خمسة"
        hundreds_and_digits = hundreds_map + pynini.cross("٠", " و") + digits
        hundreds_and_two_digit = hundreds_map + pynini.cross("", " و") + two_digit
        
        hundreds = hundreds_only | hundreds_and_digits | hundreds_and_two_digit
        
        all_numbers = up_to_99 | hundreds
        
        delete_prefix = pynini.cross('cardinal { integer: "', "")
        delete_suffix = pynini.cross('" }', "")
        
        self.fst = pynini.optimize(delete_prefix + all_numbers + delete_suffix)
