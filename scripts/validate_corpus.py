"""Validate real, reviewed corpus independently from fictional tests."""
import json
from pathlib import Path
from app.contracts.recipes import Recipe
from app.policies.eligibility import eligible

def validate(path=Path('data/recipes/catalog.json')):
    rows=json.loads(Path(path).read_text())
    records=[Recipe.model_validate(row) for row in rows]
    accepted=[r for r in records if eligible(r)]
    result={'records':len(records),'eligible_distinct':len({r.id for r in accepted}),
            'cuisines':sorted({r.cuisine for r in accepted}),'meals':sorted({m for r in accepted for m in r.meals})}
    result['passed']=(result['eligible_distinct']>=45 and result['cuisines']==['Chinese','Western'] and result['meals']==['breakfast','dinner','lunch'])
    return result
if __name__=='__main__':
    result=validate();print(json.dumps(result,indent=2));raise SystemExit(0 if result['passed'] else 1)
