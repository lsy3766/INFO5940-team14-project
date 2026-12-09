from typing import Literal
from pydantic import Field
from .common import Contract, Servings
from .recipes import IngredientLine

class Link(Contract):
    plan_id: str
    dish_id: str
    dish_revision: int = Field(ge=1)

class CookingSelection(Contract):
    recipe_id: str
    recipe_revision: int = Field(ge=1)
    servings: Servings
    actual: list[IngredientLine] | None = None
    links: list[Link] = Field(default_factory=list)

class Confirm(Contract):
    preview_id: str
    request_id: str = Field(min_length=8, max_length=128)
    action: Literal["cook", "undo"]
    confirmed: Literal[True]
