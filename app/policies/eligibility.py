from app.contracts.recipes import Recipe
from .quantities import totals

def eligible(recipe: Recipe) -> bool:
    return (not recipe.archived and recipe.provenance.reviewed and bool(recipe.provenance.permission_evidence.strip())
            and (recipe.role != "main" or bool(recipe.family.strip()))
            and all(x.amount > 0 for x in recipe.ingredients) and all(s.strip() for s in recipe.instructions))

def allowed(recipe, exclusions):
    from .identity import normalize
    return eligible(recipe) and not ({name for name, _ in totals(recipe.ingredients)} & {normalize(x) for x in exclusions})
