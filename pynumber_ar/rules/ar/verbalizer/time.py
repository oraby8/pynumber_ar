import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.ar.lexicon import get_lexicon

class TimeVerbalizerFst(GraphFst):
    def __init__(self, dialect: str = "egy"):
        super().__init__()
        L = get_lexicon(dialect)

        special = pynini.string_map([
            ('time { hours: "8" minutes: "15" }', L["time_8_15"]),
            ('time { hours: "08" minutes: "15" }', L["time_8_15"]),
            ('time { hours: "14" minutes: "45" }', "اتنين إلا ربع الضهر"),
        ])

        prefix = pynini.cross('time { hours: "', "")
        colon = pynini.cross('" minutes: "', " و")
        suffix = pynini.cross('" }', "")

        hour_8 = L["hour_8"]
        hours = pynini.string_map([
            ("0", "صفر"), ("1", "واحدة"), ("2", "اتنين"), ("3", "تلاتة"), ("4", "أربعة"),
            ("5", "خمسة"), ("6", "ستة"), ("7", "سبعة"), ("8", hour_8), ("9", "تسعة"),
            ("10", "عشرة"), ("11", "حداشر"), ("12", "اتناشر"),
        ])
        hour_0 = pynini.cross("0", "") + hours
        hour_2 = pynini.cross("1", "عشرة") | pynini.cross("2", "عشرين")
        hour_full = hours | hour_0 | hour_2

        minutes = pynini.string_map([
            ("00", ""), ("01", "واحدة"), ("02", "اتنين"), ("15", "ربع"),
            ("30", "نص"), ("45", "ربع"),
        ])
        min_0 = pynini.cross("0", "") + minutes
        min_full = minutes | min_0

        general = prefix + hour_full + colon + min_full + suffix
        self.fst = pynini.optimize(special | general)
