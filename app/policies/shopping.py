from decimal import Decimal
from app.contracts.errors import require
from .quantities import totals, scaled

def shopping(plan, stock, recipes):
    demand = []
    for slot in plan.slots:
        for dish in slot.dishes:
            if dish.state == "outstanding":
                require((dish.recipe_id,dish.recipe_revision) in recipes,"IneligibleRecipe","Resolve missing planned recipe references.")
                recipe = recipes[(dish.recipe_id, dish.recipe_revision)]
                from .eligibility import eligible
                require(eligible(recipe), "IneligibleRecipe", "Resolve archived/ineligible planned recipes.")
                demand.extend(scaled(recipe, dish.servings))
    needed={}
    for line in demand:
        from .quantities import canonical
        value=canonical(line);key=(value.ingredient,value.unit)
        needed[key]=needed.get(key,Decimal(0))+value.amount
    available=totals(stock.lines)
    result=[]
    for (name,unit),amount in sorted(needed.items()):
        dimensions={k[1] for k in needed if k[0]==name}|{k[1] for k in available if k[0]==name}
        unresolved=len(dimensions)>1
        stock_amount=available.get((name,unit),Decimal(0))
        result.append({'ingredient':name,'unit':unit,'needed':str(amount),'available':str(stock_amount),
                       'shortage':None if unresolved else str(max(Decimal(0),amount-stock_amount)),
                       'unresolved':unresolved,'note':'Resolve incompatible source/stock dimensions; no density conversion inferred.' if unresolved else ''})
    return result
