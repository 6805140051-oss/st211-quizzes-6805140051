import pytest
from solution import roman_to_int, int_to_roman


@pytest.mark.parametrize("roman,number", [
    ("I", 1), ("V", 5), ("X", 10), ("L", 50), ("C", 100),
    ("D", 500), ("M", 1000), ("III", 3), ("VIII", 8), ("IV", 4),
    ("IX", 9), ("XL", 40), ("XC", 90), ("CD", 400), ("CM", 900),
    ("XLIV", 44), ("MCMXCIV", 1994), ("MMXXVI", 2026), ("MMMCMXCIX", 3999),
])
def test_known_conversions(roman, number):
    assert roman_to_int(roman) == number
    assert int_to_roman(number) == roman


def test_case_insensitive_input():
    assert roman_to_int("mCmXcIv") == 1994


@pytest.mark.parametrize("text", ["", " ", "X ", "A", "IIII", "IC", "IIV",
                                  "VX", "VV", "MMMM", "IXIX", "XII3"])
def test_invalid_spelling(text):
    with pytest.raises(ValueError):
        roman_to_int(text)


@pytest.mark.parametrize("number", [-1, 0, 4000])
def test_out_of_range(number):
    with pytest.raises(ValueError):
        int_to_roman(number)


def test_invalid_types():
    with pytest.raises(TypeError):
        roman_to_int(None)
    with pytest.raises(TypeError):
        int_to_roman(True)


def test_round_trip():
    for number in range(1, 4000):
        assert roman_to_int(int_to_roman(number)) == number
