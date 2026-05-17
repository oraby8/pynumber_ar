import pynini
from pynumber_ar.graph_fst import GraphFst

class TimeVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        zero_hour = pynini.cross("٠٠", "صفر")
        
        # Feminine digits for hours and minutes (since both 'ساعة' and 'دقيقة' are feminine)
        fem_digits_list = [
            ("١", "واحدة"), ("٢", "اثنتان"), ("٣", "ثلاث"), ("٤", "أربع"), 
            ("٥", "خمس"), ("٦", "ست"), ("٧", "سبع"), ("٨", "ثماني"), ("٩", "تسع")
        ]
        fem_digits = pynini.string_map(fem_digits_list)
        
        hour_0_digit = pynini.cross("٠", "") + fem_digits
        
        fem_ten = pynini.cross("١٠", "عشر")
        
        fem_teens_list = [
            ("١١", "إحدى عشرة"), ("١٢", "اثنتا عشرة"), ("١٣", "ثلاث عشرة"), 
            ("١٤", "أربع عشرة"), ("١٥", "خمس عشرة"), ("١٦", "ست عشرة"), 
            ("١٧", "سبع عشرة"), ("١٨", "ثماني عشرة"), ("١٩", "تسع عشرة")
        ]
        fem_teens = pynini.string_map(fem_teens_list)
        
        ties_list = [
            ("٢", "عشرون"), ("٣", "ثلاثون"), ("٤", "أربعون"), ("٥", "خمسون")
        ]
        ties = pynini.string_map(ties_list)
        
        # For compound numbers ending in 1, it's typically "إحدى" (e.g. 21 = إحدى وعشرون)
        compound_ones_list = [
            ("١", "إحدى"), ("٢", "اثنتان"), ("٣", "ثلاث"), ("٤", "أربع"), 
            ("٥", "خمس"), ("٦", "ست"), ("٧", "سبع"), ("٨", "ثماني"), ("٩", "تسع")
        ]
        
        fem_digits_and_ties_map = []
        for t_k, t_v in ties_list:
            for d_k, d_v in compound_ones_list:
                fem_digits_and_ties_map.append((t_k + d_k, d_v + " و" + t_v))
        fem_digits_and_ties = pynini.string_map(fem_digits_and_ties_map)
        
        min_11_59_source = fem_teens | fem_digits_and_ties | (ties + pynini.cross("٠", ""))
        hour_two_digit = fem_ten | min_11_59_source
        
        hours_map = zero_hour | hour_0_digit | hour_two_digit
        
        min_00 = pynini.cross("٠٠", "")
        
        min_01 = pynini.cross("٠١", " ودقيقة واحدة")
        min_02 = pynini.cross("٠٢", " ودقيقتان")
        
        min_03_09_map = pynini.string_map([
            ("٣", "ثلاث"), ("٤", "أربع"), ("٥", "خمس"), ("٦", "ست"), 
            ("٧", "سبع"), ("٨", "ثماني"), ("٩", "تسع")
        ])
        min_03_09 = pynini.cross("٠", " و") + min_03_09_map + pynini.cross("", " دقائق")
        
        min_10 = pynini.cross("١٠", " وعشر دقائق")
        
        min_11_59 = pynini.cross("", " و") + min_11_59_source + pynini.cross("", " دقيقة")
        
        minutes_map = min_00 | min_01 | min_02 | min_03_09 | min_10 | min_11_59
        
        prefix = pynini.cross('time { hours: "', "")
        colon = pynini.cross('" minutes: "', "")
        suffix = pynini.cross('" }', "")
        
        self.fst = pynini.optimize(prefix + hours_map + colon + minutes_map + suffix)
