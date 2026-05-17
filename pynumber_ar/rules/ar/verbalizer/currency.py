import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst

class CurrencyVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        cardinal = CardinalVerbalizerFst()
        numbers_fst = cardinal.numbers_fst
        
        delete_prefix = pynini.cross('currency { integer_part: "', "")
        
        currency_map = pynini.string_map([
            ('" currency: "$" }', " دولارات"),
            ('" currency: "درهم" }', " درهما")
        ])
        
        self.fst = pynini.optimize(delete_prefix + numbers_fst + currency_map)
