import pynini
import pytest
from pynumber_ar.rules.ar.verbalizer.time import TimeVerbalizerFst

@pytest.fixture(scope="module")
def verbalizer_fst():
    return TimeVerbalizerFst().fst

@pytest.mark.parametrize(
    "input_str, expected",
    [
        ('time { hours: "١٠" minutes: "٣٠" }', "عشرة وثلاثون دقيقة"),
        ('time { hours: "٠١" minutes: "٠٥" }', "واحد وخمس دقائق"),
        ('time { hours: "١٢" minutes: "٠٠" }', "اثنا عشر"),
        ('time { hours: "٠٠" minutes: "٠٠" }', "صفر"),
        ('time { hours: "٢٣" minutes: "٥٩" }', "ثلاثة وعشرون وتسعة وخمسون دقيقة"),
        ('time { hours: "٠١" minutes: "٠١" }', "واحد ودقيقة واحدة"),
        ('time { hours: "٠١" minutes: "٠٢" }', "واحد ودقيقتان"),
        ('time { hours: "٠١" minutes: "٠٣" }', "واحد وثلاث دقائق"),
        ('time { hours: "٠١" minutes: "١٠" }', "واحد وعشر دقائق"),
        ('time { hours: "٠١" minutes: "١١" }', "واحد وأحد عشر دقيقة"),
        ('time { hours: "٠١" minutes: "٢١" }', "واحد وواحد وعشرون دقيقة"),
    ]
)
def test_ar_time_verbalizer_positive(verbalizer_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ verbalizer_fst).string()
    assert output == expected
