import pynini
from pynumber_ar.graph_fst import GraphFst

class CurrencyFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        digit = pynini.union(*"٠١٢٣٤٥٦٧٨٩")
        integer = pynini.closure(digit, 1)
        
        opt_space = pynini.closure(pynini.accep(" "), 0, 1)
        
        prefix = pynini.cross("", 'currency { integer_part: "')
        suffix_dollar = opt_space + pynini.cross("$", '" currency: "$" }')
        suffix_dirham = opt_space + pynini.cross("درهم", '" currency: "درهم" }') | pynini.cross(" درهم", '" currency: "درهم" }') # to allow " درهم" and "درهم"
        
        pattern1 = prefix + integer + (suffix_dollar | suffix_dirham)
        
        frac_sep = pynini.cross(pynini.union(".", ",", "٫"), '" fractional_part: "')
        pattern2 = prefix + integer + frac_sep + integer + (suffix_dollar | suffix_dirham)
        
        self.fst = pynini.optimize(pattern1 | pattern2)
