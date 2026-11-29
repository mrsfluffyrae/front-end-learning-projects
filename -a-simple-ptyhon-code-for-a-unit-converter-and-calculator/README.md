# Hardware Shop Tools

Two small command-line tools (Python 3.11, standard library only).

## converter.py

Converts between kg/g, km/m and l/ml (both directions).

```
python converter.py 2.5 kg g      ->  2.5 kg = 2500 g
python converter.py 1500 m km     ->  1500 m = 1.5 km
python converter.py 750 ml l      ->  750 ml = 0.75 l
```

**Types:** the value arrives as a `str`, is cast to `Decimal`, and `convert()`
returns a `Decimal` (exact, because every factor is a power of ten).
Negative values, words, `NaN` and unsupported pairs (e.g. `kg` to `km`) give
a clear error message instead of a crash.

## orders.py

Reads `QTY PRICE` pairs (at least two items), applies VAT (default 16 %,
change with `--vat`), and prints an aligned table.

```
python orders.py --vat 16 3 12.50 2 4.99
```

```
Item     Qty  Unit price  Line total
------------------------------------
1          3       12.50       37.50
2          2        4.99        9.98
------------------------------------
Subtotal                       47.48
VAT (16%)                       7.60
TOTAL                          55.08
```

**Hand check:** 3 x 12.50 = 37.50; 2 x 4.99 = 9.98; subtotal 47.48;
VAT = 47.48 x 0.16 = 7.5968, rounds to 7.60; total 55.08. Matches.

**Types:** quantity is `int`; prices, VAT and all money are `Decimal`, always
built from strings. **Rounding rule:** each line total is rounded to 2
decimals (half up), VAT is rounded once on the subtotal, so the printed
numbers always add up.

Negative quantities or prices, non-numbers, and fewer than two items are
rejected with a message.

## The float problem (and the fix)

Run `python orders.py --demo`:

```
float:   0.1 + 0.2 = 0.30000000000000004
float:   round(2.675, 2) = 2.67
Decimal: 0.1 + 0.2 = 0.3
Decimal: money(2.675) = 2.68
```

Computers store floats in binary, and numbers like 0.1 and 2.675 cannot be
stored exactly. Tiny errors appear, and `round(2.675, 2)` gives 2.67 when a
customer expects 2.68.

**Mitigation:** use `decimal.Decimal` for money, create it from a **string**
(`Decimal("2.675")`, never `Decimal(2.675)`), and round with
`quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)` at one defined point.

## Edge cases tested

| Case | Command | Result |
|------|---------|--------|
| Zero quantity | `orders.py 0 10.00 1 2.675` | line total 0.00, no error |
| Rounding boundary | same command | 2.675 becomes 2.68 |
| Huge price | `orders.py 2 99999999999999999999.99 1 0.01` | exact total, table widens to fit |
| Negative quantity | `orders.py -1 5 2 3` | "Quantity cannot be negative." |
| Negative price | `orders.py 1 -5 2 3` | "Price cannot be negative." |
| Word as price | `orders.py 1 x 2 3` | "Price 'x' is not a number." |
| One item only | `orders.py 1 5` | asks for at least two items |
| Negative / word / NaN in converter | `converter.py -3 kg g` | clear error message |
