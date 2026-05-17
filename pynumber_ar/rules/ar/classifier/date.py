import pynini
from pynumber_ar.graph_fst import GraphFst

class DateFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        # Accept exactly 4 digits, but restrict starting digit to ١-٩
        non_zero_digit = pynini.union(*"١٢٣٤٥٦٧٨٩")
        digit = pynini.union(*"٠١٢٣٤٥٦٧٨٩")
        year = non_zero_digit + digit + digit + digit
        
        # Tag it with date { year: "..." }
        prefix = pynini.cross("", 'date { year: "')
        suffix = pynini.cross("", '" }')
        
        self.fst = pynini.optimize(prefix + year + suffix)
