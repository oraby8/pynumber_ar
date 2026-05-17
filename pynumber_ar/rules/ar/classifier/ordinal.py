import pynini

class OrdinalFst:
    def __init__(self):
        digits = pynini.union("١", "٢", "٣", "٤", "٥", "٦", "٧", "٨", "٩")
        prefix = pynini.cross("الـ ", 'ordinal { integer: "')
        suffix = pynini.cross("", '" }')
        self.fst = (prefix + digits + suffix).optimize()
