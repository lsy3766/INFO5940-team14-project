from typing import Literal
from pydantic import Field
from .common import Amount, Contract, Servings

class IngredientLine(Contract):
    ingredient: str = Field(min_length=1, max_length=160)
    amount: Amount
    unit: Literal["g", "kg", "ml", "l", "count"]

class Provenance(Contract):
    source: str = Field(min_length=1)
    retrieved: str = Field(min_length=1)
    permission_evidence: str = ""
    reviewed: bool = False
    credit: str = ""
    history: str = ""
    license: str = ""
    changes: str = ""
    machine_translated: bool = False

class Recipe(Contract):
    id: str
    revision: int = Field(ge=1)
    title: str = Field(min_length=1)
    base_servings: Servings
    ingredients: list[IngredientLine] = Field(min_length=1)
    instructions: list[str] = Field(min_length=1)
    meals: list[Literal["breakfast", "lunch", "dinner"]] = Field(min_length=1)
    cuisine: Literal["Chinese", "Western"]
    minutes: int = Field(gt=0)
    role: Literal["main", "side"]
    family: str = ""
    provenance: Provenance
    archived: bool = False
    base_revision: str | None = None
