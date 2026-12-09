from decimal import Decimal
from hashlib import sha256
from typing import Annotated
from uuid import uuid4
from pydantic import BaseModel, ConfigDict, Field, PlainSerializer

Amount = Annotated[Decimal, Field(allow_inf_nan=False, ge=0), PlainSerializer(str)]
Servings = Annotated[int, Field(strict=True, ge=1, le=10)]

class Contract(BaseModel):
    model_config = ConfigDict(extra="forbid", validate_assignment=True)

def new_id() -> str:
    return uuid4().hex

def fingerprint(model: BaseModel) -> str:
    return sha256(model.model_dump_json().encode()).hexdigest()
