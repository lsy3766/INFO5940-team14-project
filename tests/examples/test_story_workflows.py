import json
from pathlib import Path
from app.contracts.recipes import Recipe
from app.contracts.planning import Plan
from app.contracts.inventory import Preferences
from app.preferences.service import PreferencesService
from app.planning.service import PlanningService
from tests.examples.test_planning_shopping import make_plan

def test_real_approved_corpus_has_full_coverage():
    from scripts.validate_corpus import validate
    result=validate();assert result['passed'] and result['eligible_distinct']==45
    records=[Recipe.model_validate(r) for r in json.loads(Path('data/recipes/catalog.json').read_text())]
    assert all(r.provenance.credit and r.provenance.history and r.provenance.license=='CC-BY-SA-4.0' for r in records)

def test_manual_plan_time_serving_override_and_annotations(services,recipe):
    g,r,i,c=services;p=make_plan(recipe);before=i.read()
    profile=g.save_profile(Preferences(diners=10))
    service=PlanningService(g,PreferencesService(g),r,i)
    p.slots[0].dishes[0].servings=2;p.slots[0].minutes=20
    p.permissions=[f.key for f in service.validate(p) if not f.hard]
    saved=service.save(p,0)
    assert saved.slots[0].dishes[0].servings==2 and saved.slots[0].minutes==20 and g.profile().diners==10
    new=saved.model_copy(deep=True);new.revision+=1;new.draft_id='annotation-review';new.permissions=[]
    new.slots[0].dishes[0].state='annotation-resolved';new.slots[0].dishes[0].annotation='Leftovers from prior cooking'
    new.slots[1].dishes[0].state='annotation-resolved';new.slots[1].dishes[0].annotation='Takeout'
    new.permissions=[f.key for f in service.validate(new) if not f.hard]
    assert g.plan(p.id).slots[0].dishes[0].state=='outstanding'
    service.save(new,saved.revision)
    assert g.plan(p.id).slots[0].dishes[0].annotation=='Leftovers from prior cooking'
    assert i.read()==before and c.history()==[]

def test_manual_partial_draft_requires_explicit_skips_before_save(services):
    from app.contracts.planning import Slot,Dish
    from app.contracts.errors import DomainError
    import pytest
    g,r,i,c=services;service=PlanningService(g,PreferencesService(g),r,i)
    draft=Plan(id='manual-partial',revision=1,start_date='2026-12-08',slots=[Slot(day=d,meal=m) for d in range(5) for m in ['breakfast','lunch','dinner']])
    draft.slots[0].dishes=[Dish(id='chosen',recipe_id='rice',recipe_revision=1,servings=1)]
    assert len(service.validate(draft))==14
    before=i.read();shopping=service.shopping(draft)
    assert len(shopping['lines'])==1 and i.read()==before
    with pytest.raises(DomainError):service.save(draft,0)
    for slot in draft.slots:
        if not slot.dishes:slot.skipped=True
    saved=service.save(draft,0)
    assert sum(s.skipped for s in saved.slots)==14 and i.read()==before and c.history()==[]

def test_agent_generated_schema_still_requires_nonempty_meals():
    import pytest
    from app.orchestration.tools import ValidateArgs
    payload={'slots':[{'day':d,'meal':m,'dishes':[]} for d in range(5) for m in ['breakfast','lunch','dinner']]}
    with pytest.raises(ValueError):ValidateArgs.model_validate(payload)
