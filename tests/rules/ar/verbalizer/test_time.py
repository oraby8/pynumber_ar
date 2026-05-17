import pynini
import pytest
from pynumber_ar.rules.ar.verbalizer.time import TimeVerbalizerFst

@pytest.fixture(scope="module")
def verbalizer_fst():
    return TimeVerbalizerFst().fst

@pytest.mark.parametrize(
    "input_str, expected",
    [
        ('time { hours: "١٠" minutes: "٣٠" }', "عشر وثلاثون دقيقة"),
        ('time { hours: "٠١" minutes: "٠٥" }', "واحدة وخمس دقائق"),
        ('time { hours: "١٢" minutes: "٠٠" }', "اثنتا عشرة"),
        ('time { hours: "٠٠" minutes: "٠٠" }', "صفر"),
        ('time { hours: "٢٣" minutes: "٥٩" }', "ثلاث وعشرون وتسع وخمسون دقيقة"),
        ('time { hours: "٠١" minutes: "٠١" }', "واحدة ودقيقة واحدة"),
        ('time { hours: "٠١" minutes: "٠٢" }', "واحدة ودقيقتان"),
        ('time { hours: "٠١" minutes: "٠٣" }', "واحدة وثلاث دقائق"),
        ('time { hours: "٠١" minutes: "١٠" }', "واحدة وعشر دقائق"),
        ('time { hours: "٠١" minutes: "١١" }', "واحدة وإحدى عشرة دقيقة"),
        ('time { hours: "٠١" minutes: "٢١" }', "واحدة وإحدى وعشرون دقيقة"),
    ]
)
def test_ar_time_verbalizer_positive(verbalizer_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ verbalizer_fst).string()
    assert output == expected
