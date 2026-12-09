from decimal import Decimal, ROUND_HALF_UP
from app.contracts.recipes import IngredientLine, Recipe
from app.contracts.errors import require
from .identity import normalize

UNITS = {"g": ("g", Decimal(1)), "kg": ("g", Decimal(1000)),
         "ml": ("ml", Decimal(1)), "l": ("ml", Decimal(1000)), "count": ("count", Decimal(1))}
QUANTUM = Decimal("0.001")

def canonical(line: IngredientLine, actual=False) -> IngredientLine:
    unit, factor = UNITS[line.unit]
    amount = line.amount * factor
    require(amount.is_finite() and amount >= 0, "InvalidQuantity", "Amount must be finite and nonnegative.")
    if actual:
        require(amount == amount.quantize(QUANTUM), "InvalidQuantity", "Use at most 0.001 g/ml precision.")
        require(unit != "count" or amount == amount.to_integral_value(), "QuantityReviewRequired", "Confirm a whole count explicitly.")
    return IngredientLine(ingredient=normalize(line.ingredient), amount=amount, unit=unit)

def totals(lines: list[IngredientLine]) -> dict[tuple[str, str], Decimal]:
    result = {}
    for raw in lines:
        line = canonical(raw)
        key = (line.ingredient, line.unit)
        require(not any(k[0] == key[0] and k[1] != key[1] for k in result), "UnsupportedUnit", "One ingredient has incompatible dimensions.")
        result[key] = result.get(key, Decimal(0)) + line.amount
    return result

def scaled(recipe: Recipe, servings: int) -> list[IngredientLine]:
    require(type(servings) is int and 1 <= servings <= 10, "InvalidInput", "Servings must be an integer from 1 to 10.")
    return [canonical(line).model_copy(update={"amount": canonical(line).amount * Decimal(servings) / Decimal(recipe.base_servings)}) for line in recipe.ingredients]

def reviewed(lines: list[IngredientLine]) -> tuple[list[IngredientLine], list[dict]]:
    output, notices = [], []
    for (name, unit), exact in totals(lines).items():
        amount = exact if unit == "count" else exact.quantize(QUANTUM, rounding=ROUND_HALF_UP)
        require(not (exact > 0 and amount == 0), "QuantityReviewRequired", "A positive amount is below supported precision.")
        if exact != amount or unit == "count" and amount != amount.to_integral_value():
            notices.append({"ingredient": name, "exact": str(exact), "proposed": str(amount), "whole_count_required": unit == "count"})
        output.append(IngredientLine(ingredient=name, amount=amount, unit=unit))
    return output, notices
