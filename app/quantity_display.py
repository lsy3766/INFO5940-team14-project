"""Read-only quantity labels; never use these strings in write payloads."""
from decimal import Decimal, ROUND_HALF_UP, localcontext

def display_amount(value):
    amount = Decimal(str(value))
    if not amount.is_finite():
        return "Unavailable"
    if not amount:
        return "0"
    if abs(amount) < Decimal("0.01"):
        return "<0.01" if amount > 0 else ">-0.01"
    with localcontext() as context:
        context.prec = max(28, len(amount.as_tuple().digits), amount.adjusted() + 4)
        rounded = amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    label = format(rounded, "f").rstrip("0").rstrip(".")
    return ("~" if rounded != amount else "") + label

def display_lines(lines):
    return [dict(line, amount=display_amount(line["amount"])) for line in lines]
