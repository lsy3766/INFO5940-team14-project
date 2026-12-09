from pydantic import Field
from .common import Contract, Servings
from .recipes import IngredientLine

class Preferences(Contract):
    revision: int = Field(ge=0, default=0)
    diners: Servings = 1
    exclusions: list[str] = Field(default_factory=list)
    breakfast_minutes: int = Field(gt=0, default=15)
    lunch_minutes: int = Field(gt=0, default=45)
    dinner_minutes: int = Field(gt=0, default=45)

class Inventory(Contract):
    version: int = Field(ge=0, default=0)
    lines: list[IngredientLine] = Field(default_factory=list)
