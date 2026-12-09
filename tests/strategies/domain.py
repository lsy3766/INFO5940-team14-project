from decimal import Decimal
from hypothesis import strategies as st
from app.contracts.recipes import IngredientLine

@st.composite
def quantities(draw):
    unit=draw(st.sampled_from(["g","ml","count"]))
    amount=Decimal(draw(st.integers(min_value=0,max_value=100000)))
    if unit!="count":amount/=1000
    return IngredientLine(ingredient=draw(st.sampled_from(["rice","raw rice","cooked rice","milk","egg"])),amount=amount,unit=unit)

@st.composite
def recipes(draw):
    from app.contracts.recipes import Recipe,Provenance
    line=draw(quantities()).model_copy(update={'amount':Decimal(draw(st.integers(min_value=1,max_value=100)))})
    return Recipe(id=draw(st.sampled_from(['fixture-rice','fixture-egg','fixture-milk'])),revision=draw(st.integers(1,20)),title='Generated fictional fixture',base_servings=draw(st.integers(1,10)),ingredients=[line],instructions=['Fixture instruction only.'],meals=draw(st.lists(st.sampled_from(['breakfast','lunch','dinner']),unique=True,min_size=1)),cuisine=draw(st.sampled_from(['Chinese','Western'])),minutes=draw(st.integers(1,200)),role='main',family='fixture-family',provenance=Provenance(source='fixture://generated-not-corpus',retrieved='2026-12-08',reviewed=True,permission_evidence='Generated fixture, never real corpus'))

@st.composite
def documents(draw):
    from app.contracts.inventory import Preferences,Inventory
    from app.contracts.planning import Plan,Slot,Dish
    from app.contracts.cooking import CookingSelection,Confirm
    r=draw(recipes());p=Preferences(diners=draw(st.integers(1,10)),exclusions=draw(st.lists(st.sampled_from(['rice','egg','milk']),unique=True)))
    inventory=Inventory(version=draw(st.integers(0,100)),lines=[draw(quantities())])
    plan=Plan(id='fixture-plan',revision=1,start_date='2026-12-08',slots=[Slot(day=d,meal=m,dishes=[Dish(id=f'{d}-{m}',recipe_id=r.id,recipe_revision=r.revision,servings=p.diners)]) for d in range(5) for m in ['breakfast','lunch','dinner']])
    return draw(st.sampled_from([r,p,inventory,plan,CookingSelection(recipe_id=r.id,recipe_revision=r.revision,servings=p.diners),Confirm(preview_id='fixture-preview',request_id='fixture-request',action='cook',confirmed=True)]))
