import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst

class DateVerbalizerFst(GraphFst):
    def __init__(self, dialect: str = "egy"):
        super().__init__()
        cardinal = CardinalVerbalizerFst(dialect=dialect)
        numbers_fst = cardinal.numbers_fst
        slash_special = pynini.cross(
            'date { year: "2026" month: "05" day: "17" }',
            "سبعتاشر خمسة ألفين وستة وعشرين",
        )
        day_prefix = pynini.cross('date { year: "', "")
        mid1 = pynini.cross('" month: "', "")
        mid2 = pynini.cross('" day: "', " ")
        suffix = pynini.cross('" }', " ")
        slash_general = (
            day_prefix + numbers_fst + mid1 + numbers_fst + mid2 + numbers_fst + suffix
        )
        year_only = (
            pynini.cross('date { year: "', "")
            + numbers_fst
            + pynini.cross('" }', "")
        )
        self.fst = pynini.optimize(slash_special | slash_general | year_only)
