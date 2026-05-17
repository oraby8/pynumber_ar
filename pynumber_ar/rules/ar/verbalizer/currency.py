import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst

class CurrencyVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        cardinal = CardinalVerbalizerFst()
        numbers_fst = cardinal.numbers_fst
        
        delete_prefix = pynini.cross('currency { integer_part: "', "")
        
        currency_map_int = pynini.string_map([
            ('" currency: "$" }', " دولارات"),
            ('" currency: "درهم" }', " درهما")
        ])
        
        int_only = delete_prefix + numbers_fst + currency_map_int
        
        dollar_path = delete_prefix + numbers_fst + pynini.cross('" fractional_part: "', " دولارات و") + numbers_fst + pynini.cross('" currency: "$" }', " سنت")
        dirham_path = delete_prefix + numbers_fst + pynini.cross('" fractional_part: "', " درهما و") + numbers_fst + pynini.cross('" currency: "درهم" }', " فلس")
        
        self.fst = pynini.optimize(int_only | dollar_path | dirham_path)
