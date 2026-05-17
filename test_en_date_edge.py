import pynini
from pynumber_ar.rules.en.classifier.date import DateFst
from pynumber_ar.rules.en.verbalizer.date import DateVerbalizerFst

classifier = DateFst().fst
verbalizer = DateVerbalizerFst().fst

for year in ["0999", "0000", "0100"]:
    try:
        class_out = pynini.shortestpath(year @ classifier).string()
        verb_out = pynini.shortestpath(class_out @ verbalizer).string()
        print(f"{year} -> {verb_out}")
    except Exception as e:
        print(f"{year} -> Error")
