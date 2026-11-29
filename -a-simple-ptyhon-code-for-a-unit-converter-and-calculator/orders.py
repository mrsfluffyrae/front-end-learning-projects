"""Hardware shop order calculator (money handled with Decimal).

Usage:
    python orders.py [--vat RATE] QTY PRICE [QTY PRICE ...]
    python orders.py --vat 16 3 12.50 2 4.99
    python orders.py --demo        (shows the float problem)

Types: quantity -> int, price and money -> Decimal (built from strings),
VAT rate -> Decimal percent.
Rounding rule: each line total is rounded to 2 decimals (half up), then the
VAT on the subtotal is rounded once, so the printed table always adds up.
"""
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP, getcontext

getcontext().prec = 50          # room for very large prices
DEFAULT_VAT = Decimal("16")     # percent, configurable with --vat
CENT = Decimal("0.01")


def money(amount):
    """Round a Decimal to 2 decimals, halves go up (2.675 -> 2.68)."""
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def parse_quantity(text):
    try:
        qty = int(text)
    except ValueError:
        raise ValueError(f"Quantity '{text}' must be a whole number.") from None
    if qty < 0:
        raise ValueError("Quantity cannot be negative.")
    return qty


def parse_price(text, what="Price"):
    try:
        price = Decimal(text.strip())
    except InvalidOperation:
        raise ValueError(f"{what} '{text}' is not a number.") from None
    if not price.is_finite():
        raise ValueError(f"{what} '{text}' is not a usable number.")
    if price < 0:
        raise ValueError(f"{what} cannot be negative.")
    return price


def calculate(items, vat_percent):
    """items = [(qty:int, price:Decimal)]. Returns (lines, subtotal, vat, total)."""
    lines = []
    for qty, price in items:
        lines.append((qty, price, money(qty * price)))
    subtotal = sum((line[2] for line in lines), Decimal("0.00"))
    vat = money(subtotal * vat_percent / 100)
    return lines, subtotal, vat, subtotal + vat


def print_table(lines, subtotal, vat, total, vat_percent):
    """Print an aligned table; column widths grow to fit huge amounts."""
    prices = [f"{money(price):,.2f}" for _, price, _ in lines]
    totals = [f"{line:,.2f}" for _, _, line in lines]
    totals += [f"{subtotal:,.2f}", f"{vat:,.2f}", f"{total:,.2f}"]
    price_w = max(len("Unit price"), *(len(p) for p in prices)) + 2
    total_w = max(len("Line total"), *(len(t) for t in totals)) + 2
    width = 6 + 6 + price_w + total_w
    print(f"{'Item':<6}{'Qty':>6}{'Unit price':>{price_w}}{'Line total':>{total_w}}")
    print("-" * width)
    for number, ((qty, _, _), price, line) in enumerate(zip(lines, prices, totals), 1):
        print(f"{number:<6}{qty:>6}{price:>{price_w}}{line:>{total_w}}")
    print("-" * width)
    label = f"VAT ({vat_percent.normalize():f}%)"
    print(f"{'Subtotal':<{width - total_w}}{f'{subtotal:,.2f}':>{total_w}}")
    print(f"{label:<{width - total_w}}{f'{vat:,.2f}':>{total_w}}")
    print(f"{'TOTAL':<{width - total_w}}{f'{total:,.2f}':>{total_w}}")


def demo_float_issue():
    print("--- Float problem ---")
    print(f"float:   0.1 + 0.2 = {0.1 + 0.2}")
    print(f"float:   round(2.675, 2) = {round(2.675, 2)}")
    print("--- Decimal fix (built from strings) ---")
    print(f"Decimal: 0.1 + 0.2 = {Decimal('0.1') + Decimal('0.2')}")
    print(f"Decimal: money(2.675) = {money(Decimal('2.675'))}")


def main(argv):
    args = argv[1:]
    if "--demo" in args:
        demo_float_issue()
        return 0
    vat_percent = DEFAULT_VAT
    try:
        if "--vat" in args:
            index = args.index("--vat")
            if index + 1 >= len(args):
                raise ValueError("--vat needs a value, e.g. --vat 16")
            vat_percent = parse_price(args[index + 1], "VAT rate")
            del args[index:index + 2]
        if len(args) < 4 or len(args) % 2 != 0:
            raise ValueError("Give at least two items as QTY PRICE pairs.")
        items = [
            (parse_quantity(args[i]), parse_price(args[i + 1]))
            for i in range(0, len(args), 2)
        ]
    except ValueError as error:
        print(f"Error: {error}")
        print("Usage: python orders.py [--vat RATE] QTY PRICE [QTY PRICE ...]")
        return 1
    print_table(*calculate(items, vat_percent), vat_percent)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
