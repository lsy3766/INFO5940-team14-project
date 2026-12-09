import unicodedata
from app.contracts.errors import require

def normalize(name: str) -> str:
    value = " ".join(unicodedata.normalize("NFKC", name).casefold().split())
    require(bool(value), "InvalidInput", "Ingredient name cannot be empty.")
    return value
