import pynini
from pynumber_ar.graph_fst import GraphFst

class CardinalVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        zero = pynini.cross("٠", "صفر")
        
        digits_list = [
            ("١", "واحد"), ("٢", "اثنان"), ("٣", "ثلاثة"), ("٤", "أربعة"), 
            ("٥", "خمسة"), ("٦", "ستة"), ("٧", "سبعة"), ("٨", "ثمانية"), ("٩", "تسعة")
        ]
        digits = pynini.string_map(digits_list)
        
        # 10
        ten = pynini.cross("١٠", "عشرة")
        
        # 11-19
        teens = pynini.string_map([
            ("١١", "أحد عشر"), ("١٢", "اثنا عشر"), ("١٣", "ثلاثة عشر"), 
            ("١٤", "أربعة عشر"), ("١٥", "خمسة عشر"), ("١٦", "ستة عشر"), 
            ("١٧", "سبعة عشر"), ("١٨", "ثمانية عشر"), ("١٩", "تسعة عشر")
        ])
        
        # 20-90
        ties_list = [
            ("٢", "عشرون"), ("٣", "ثلاثون"), ("٤", "أربعون"), ("٥", "خمسون"),
            ("٦", "ستون"), ("٧", "سبعون"), ("٨", "ثمانون"), ("٩", "تسعون")
        ]
        ties = pynini.string_map(ties_list)
        
        # Arabic constructs numbers backwards: 21 is "one and twenty"
        # Since pynini processes left-to-right and 21 is written with '2' then '1',
        # we generate the mapping explicitly for 21-99 to swap the output order.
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
        
        # Thousands
        thousands_map = pynini.string_map([
            ("١", "ألف"), ("٢", "ألفان"), ("٣", "ثلاثة آلاف"), ("٤", "أربعة آلاف"),
            ("٥", "خمسة آلاف"), ("٦", "ستة آلاف"), ("٧", "سبعة آلاف"), ("٨", "ثمانية آلاف"), ("٩", "تسعة آلاف")
        ])
        
        thousands_only = thousands_map + pynini.cross("٠٠٠", "")
        thousands_and_digits = thousands_map + pynini.cross("٠٠", " و") + digits
        thousands_and_two_digits = thousands_map + pynini.cross("٠", " و") + two_digit
        thousands_and_hundreds = thousands_map + pynini.cross("", " و") + hundreds
        
        thousands = thousands_only | thousands_and_digits | thousands_and_two_digits | thousands_and_hundreds
        
        all_numbers = up_to_99 | hundreds | thousands
        
        self.numbers_fst = pynini.optimize(all_numbers)
        
        delete_prefix = pynini.cross('cardinal { integer: "', "")
        delete_suffix = pynini.cross('" }', "")
        
        self.fst = pynini.optimize(delete_prefix + self.numbers_fst + delete_suffix)
