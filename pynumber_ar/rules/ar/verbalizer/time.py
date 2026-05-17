import pynini
from pynumber_ar.graph_fst import GraphFst

class TimeVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        zero_hour = pynini.cross("٠٠", "صفر")
        
        digits_list = [
            ("١", "واحد"), ("٢", "اثنان"), ("٣", "ثلاثة"), ("٤", "أربعة"), 
            ("٥", "خمسة"), ("٦", "ستة"), ("٧", "سبعة"), ("٨", "ثمانية"), ("٩", "تسعة")
        ]
        digits = pynini.string_map(digits_list)
        
        hour_0_digit = pynini.cross("٠", "") + digits
        
        ten = pynini.cross("١٠", "عشرة")
        
        teens = pynini.string_map([
            ("١١", "أحد عشر"), ("١٢", "اثنا عشر"), ("١٣", "ثلاثة عشر"), 
            ("١٤", "أربعة عشر"), ("١٥", "خمسة عشر"), ("١٦", "ستة عشر"), 
            ("١٧", "سبعة عشر"), ("١٨", "ثمانية عشر"), ("١٩", "تسعة عشر")
        ])
        
        ties_list = [
            ("٢", "عشرون"), ("٣", "ثلاثون"), ("٤", "أربعون"), ("٥", "خمسون")
        ]
        ties = pynini.string_map(ties_list)
        
        digits_and_ties_map = []
        for t_k, t_v in ties_list:
            for d_k, d_v in digits_list:
                digits_and_ties_map.append((t_k + d_k, d_v + " و" + t_v))
        digits_and_ties = pynini.string_map(digits_and_ties_map)
        
        hour_two_digit = ten | teens | digits_and_ties | (ties + pynini.cross("٠", ""))
        
        hours_map = zero_hour | hour_0_digit | hour_two_digit
        
        min_00 = pynini.cross("٠٠", "")
        
        min_0_digit_map = pynini.string_map([
            ("١", "واحد"), ("٢", "دقيقتان"), ("٣", "ثلاث"), ("٤", "أربع"), 
            ("٥", "خمس"), ("٦", "ست"), ("٧", "سبع"), ("٨", "ثمان"), ("٩", "تسع")
        ])
        min_0_digit = pynini.cross("٠", " و") + min_0_digit_map + pynini.cross("", " دقائق")
        
        min_10_59_map = hour_two_digit
        min_two_digit = pynini.cross("", " و") + min_10_59_map + pynini.cross("", " دقيقة")
        
        minutes_map = min_00 | min_0_digit | min_two_digit
        
        prefix = pynini.cross('time { hours: "', "")
        colon = pynini.cross('" minutes: "', "")
        suffix = pynini.cross('" }', "")
        
        self.fst = pynini.optimize(prefix + hours_map + colon + minutes_map + suffix)
