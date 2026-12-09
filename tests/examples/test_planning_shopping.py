from decimal import Decimal
from app.contracts.planning import Plan,Slot,Dish
from app.contracts.inventory import Preferences,Inventory
from app.contracts.recipes import IngredientLine
from app.policies.plan_validation import validate
from app.policies.shopping import shopping

def make_plan(recipe):
    return Plan(id='test-plan',revision=1,start_date='2026-12-08',slots=[Slot(day=d,meal=m,dishes=[Dish(id=f'{d}-{m}',recipe_id=recipe.id,recipe_revision=1)]) for d in range(5) for m in ['breakfast','lunch','dinner']])

def test_family_across_meals_and_exact_permission(recipe):
    p=make_plan(recipe);f=validate(p,Preferences(),{('rice',1):recipe})
    assert len([x for x in f if not x.hard])==4
    p.permissions=[x.key for x in f];assert validate(p,Preferences(),{('rice',1):recipe})==[]
    p.revision=2;assert validate(p,Preferences(),{('rice',1):recipe})

def test_stock_credited_once_and_completed_ignored(recipe):
    p=make_plan(recipe)
    for s in p.slots[2:]:s.dishes[0].state='skipped'
    stock=Inventory(lines=[IngredientLine(ingredient='raw rice',amount=50,unit='g')])
    result=shopping(p,stock,{('rice',1):recipe})
    assert Decimal(result[0]['shortage'])==150
    p.slots[0].dishes[0].state='completed'
    assert Decimal(shopping(p,stock,{('rice',1):recipe})[0]['shortage'])==50

def test_exact_shared_scaling_and_dimension_findings(recipe):
    from app.policies.quantities import scaled
    r=recipe.model_copy(deep=True);r.base_servings=2;r.ingredients[0].amount=Decimal(150)
    assert scaled(r,4)[0].amount==300
    p=make_plan(r)
    for s in p.slots[2:]:s.dishes[0].state='skipped'
    p.slots[0].dishes[0].servings=4
    # Second dish is a distinct reviewed recipe needing 400 g at one serving.
    other=r.model_copy(deep=True);other.id='other';other.base_servings=1;other.ingredients[0].amount=Decimal(400)
    p.slots[1].dishes[0].recipe_id='other'
    stock=Inventory(lines=[IngredientLine(ingredient='raw rice',amount='0.5',unit='kg')])
    assert Decimal(shopping(p,stock,{('rice',1):r,('other',1):other})[0]['shortage'])==200
    stock.lines=[IngredientLine(ingredient='raw rice',amount=500,unit='ml')]
    result=shopping(p,stock,{('rice',1):r,('other',1):other})
    assert result[0]['unresolved'] and result[0]['shortage'] is None
