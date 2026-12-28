from lab01_calculator import add, divide


def test_corrected_sum():
    result = add(2, 2)
    assert result == 4
