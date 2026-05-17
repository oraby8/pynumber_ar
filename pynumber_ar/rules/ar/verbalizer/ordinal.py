import pynini

class OrdinalVerbalizerFst:
    def __init__(self):
        mapping = pynini.string_map([
            ("١", "الأول"),
            ("٢", "الثاني"),
            ("٣", "الثالث"),
            ("٤", "الرابع"),
            ("٥", "الخامس"),
            ("٦", "السادس"),
            ("٧", "السابع"),
            ("٨", "الثامن"),
            ("٩", "التاسع"),
        ])
        prefix = pynini.cross('ordinal { integer: "', "")
        suffix = pynini.cross('" }', "")
        self.fst = (prefix + mapping + suffix).optimize()
