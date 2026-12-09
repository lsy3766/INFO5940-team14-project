from typing import Literal
from pydantic import Field, field_validator
from datetime import date
from .common import Contract, Servings, new_id

class Dish(Contract):
    id: str
    revision: int = Field(ge=1, default=1)
    recipe_id: str
    recipe_revision: int = Field(ge=1)
    servings: Servings = 1
    state: Literal["outstanding", "completed", "skipped", "annotation-resolved"] = "outstanding"
    annotation: str = ""
    event_id: str | None = None

class Slot(Contract):
    day: int = Field(ge=0, le=4)
    meal: Literal["breakfast", "lunch", "dinner"]
    dishes: list[Dish] = Field(default_factory=list)
    skipped: bool = False
    minutes: int | None = Field(gt=0, default=None)

class Plan(Contract):
    id: str
    revision: int = Field(ge=1)
    draft_id: str = Field(default_factory=new_id)
    start_date: str
    slots: list[Slot] = Field(min_length=15, max_length=15)
    permissions: list[str] = Field(default_factory=list)

    @field_validator('start_date')
    @classmethod
    def valid_date(cls,value):
        date.fromisoformat(value)
        return value

class Finding(Contract):
    code: str
    key: str
    message: str
    hard: bool
