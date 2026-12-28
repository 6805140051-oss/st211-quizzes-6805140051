"""Canonical Roman numerals from I to MMMCMXCIX."""

_DIGITS = (
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
)
_VALUES = {symbol: value for value, symbol in _DIGITS if len(symbol) == 1}


def int_to_roman(number):
    if type(number) is not int:
        raise TypeError("Expected an integer")
    if not 1 <= number <= 3999:
        raise ValueError("Expected an integer from 1 to 3999")
    parts = []
    for value, symbol in _DIGITS:
        count, number = divmod(number, value)
        parts.append(symbol * count)
    return "".join(parts)


def roman_to_int(text):
    if not isinstance(text, str):
        raise TypeError("Expected a string")
    if not text or not text.isascii():
        raise ValueError("Expected Roman letters")
    letters = text.upper()
    total = previous = 0
    for symbol in reversed(letters):
        if symbol not in _VALUES:
            raise ValueError("Unknown Roman symbol")
        value = _VALUES[symbol]
        total += -value if value < previous else value
        previous = value
    # Re-encoding rejects malformed spellings such as IIV or IC.
    if not 1 <= total <= 3999 or int_to_roman(total) != letters:
        raise ValueError("Invalid Roman numeral")
    return total
