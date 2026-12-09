from decimal import Decimal
import pytest
from app.quantity_display import display_amount, display_lines

@pytest.mark.parametrize("value,expected", [
    ("0.1666666666666666666666666667", "~0.17"),
    ("67.41666666666666666666666667", "~67.42"),
    ("187.500", "187.5"), ("150", "150"), ("0.5", "0.5"),
    ("0.00000000000001", "<0.01"), ("-0.001", ">-0.01"),
    ("0", "0"), ("-0.00", "0"), ("1.005", "~1.01"),
    ("NaN", "Unavailable"), ("1E+30", "1000000000000000000000000000000"),
])
def test_readable_quantities(value, expected):
    assert display_amount(value) == expected

def test_display_does_not_modify_actual_quantities():
    original = [{"ingredient": "butter", "amount": Decimal("67.41666666666666666666666667"), "unit": "g"}]
    shown = display_lines(original)
    assert shown[0]["amount"] == "~67.42"
    assert original[0]["amount"] == Decimal("67.41666666666666666666666667")
    assert shown[0]["unit"] == "g"
