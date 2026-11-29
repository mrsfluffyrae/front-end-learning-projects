"""Metric unit converter: kg/g, km/m and l/ml.

Usage:
    python converter.py VALUE FROM_UNIT TO_UNIT
    python converter.py 2.5 kg g

Return type: convert() returns a Decimal, because every factor is a power of
ten and Decimal keeps the answer exact (no 0.30000000000000004 surprises).
Input type: the value is read as a string (from the command line) and cast
to Decimal; it is never mixed with maths as a str.
"""
import sys
from decimal import Decimal, InvalidOperation

# How many of the SMALL unit fit in one BIG unit.
PAIRS = {
    ("kg", "g"): Decimal("1000"),
    ("km", "m"): Decimal("1000"),
    ("l", "ml"): Decimal("1000"),
}


def build_factors():
    """Return a dict of (from, to) -> multiplier for both directions."""
    factors = {}
    for (big, small), size in PAIRS.items():
        factors[(big, small)] = size          # kg -> g : multiply
        factors[(small, big)] = 1 / size      # g -> kg : divide
        factors[(big, big)] = Decimal(1)
        factors[(small, small)] = Decimal(1)
    return factors


FACTORS = build_factors()


def parse_value(text):
    """Cast text to a non-negative, finite Decimal or raise ValueError."""
    try:
        value = Decimal(text.strip())
    except InvalidOperation:
        raise ValueError(f"'{text}' is not a number.") from None
    if not value.is_finite():
        raise ValueError(f"'{text}' is not a usable number.")
    if value < 0:
        raise ValueError("Value cannot be negative.")
    return value


def convert(value, from_unit, to_unit):
    """Convert a Decimal value between units. Returns a Decimal."""
    key = (from_unit.lower(), to_unit.lower())
    if key not in FACTORS:
        raise ValueError(
            f"Cannot convert {from_unit} to {to_unit}. "
            "Supported: kg<->g, km<->m, l<->ml."
        )
    return value * FACTORS[key]


def main(argv):
    if len(argv) != 4:
        print("Usage: python converter.py VALUE FROM_UNIT TO_UNIT")
        print("Example: python converter.py 2.5 kg g")
        return 1
    try:
        value = parse_value(argv[1])
        result = convert(value, argv[2], argv[3])
    except ValueError as error:
        print(f"Error: {error}")
        return 1
    print(f"{value.normalize():f} {argv[2]} = {result.normalize():f} {argv[3]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
