import pynini
from pynumber_ar.graph_fst import GraphFst

class CurrencyFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        digit = pynini.union(*"٠١٢٣٤٥٦٧٨٩")
        integer = pynini.closure(digit, 1)
        
        prefix = pynini.cross("", 'currency { integer_part: "')
        suffix_dollar = pynini.cross("$", '" currency: "$" }')
        suffix_dirham = pynini.cross(" درهم", '" currency: "درهم" }')
        
        pattern = prefix + integer + (suffix_dollar | suffix_dirham)
        
        self.fst = pynini.optimize(pattern)
