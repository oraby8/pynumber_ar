import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.ar.cardinal_builder import build_numbers_fst

class CardinalVerbalizerFst(GraphFst):
    def __init__(self, dialect: str = "egy"):
        super().__init__()
        self.dialect = dialect
        self.numbers_fst = build_numbers_fst(dialect)
        delete_prefix = pynini.cross('cardinal { integer: "', "")
        delete_suffix = pynini.cross('" }', "")
        self.fst = pynini.optimize(delete_prefix + self.numbers_fst + delete_suffix)
