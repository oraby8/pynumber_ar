import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.ar.cardinal_builder import build_digit_fst
from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst

class DecimalVerbalizerFst(GraphFst):
    def __init__(self, dialect: str = "egy"):
        super().__init__()
        digit_spoken = build_digit_fst(dialect)
        cardinal = CardinalVerbalizerFst(dialect=dialect)
        numbers_fst = cardinal.numbers_fst
        delete_int_prefix = pynini.cross('decimal { integer_part: "', "")
        convert_point = pynini.cross('" fractional_part: "', " فاصلة ")
        delete_suffix = pynini.cross('" }', "")
        frac_digits = digit_spoken + pynini.closure(
            pynini.cross("", " ") + digit_spoken
        )
        self.fst = pynini.optimize(
            delete_int_prefix
            + numbers_fst
            + convert_point
            + (numbers_fst | frac_digits)
            + delete_suffix
        )
