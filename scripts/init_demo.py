"""Explicit non-destructive loading of the approved seed catalogue."""
import json
from pathlib import Path
from app.bootstrap import build
from app.config import Config
from app.contracts.recipes import Recipe

def initialize(config=None):
    services=build(config)
    existing={r.id for r in services.recipes.all_records()}
    records=[Recipe.model_validate(x) for x in json.loads(Path('data/recipes/catalog.json').read_text())]
    for r in records:
        if r.id not in existing:services.recipes.save(r,0)
    return {'status':'approved catalogue imported; inventory left unchanged','coverage':services.recipes.coverage()}
if __name__=='__main__':print(json.dumps(initialize(),indent=2))
