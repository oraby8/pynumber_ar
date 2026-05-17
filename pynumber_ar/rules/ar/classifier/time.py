import pynini
from pynumber_ar.graph_fst import GraphFst

class TimeFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        ar_digits = "٠١٢٣٤٥٦٧٨٩"
        hour_01 = pynini.union("٠", "١") + pynini.union(*ar_digits)
        hour_2 = pynini.accep("٢") + pynini.union(*"٠١٢٣")
        hours = hour_01 | hour_2
        
        minutes = pynini.union(*"٠١٢٣٤٥") + pynini.union(*ar_digits)
        
        prefix = pynini.cross("", 'time { hours: "')
        colon = pynini.cross(":", '" minutes: "')
        suffix = pynini.cross("", '" }')
        
        self.fst = pynini.optimize(prefix + hours + colon + minutes + suffix)
