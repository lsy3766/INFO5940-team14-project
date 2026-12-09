from decimal import Decimal
from hypothesis import given,strategies as st,settings,HealthCheck
from app.contracts.inventory import Inventory
from app.contracts.recipes import IngredientLine
from app.policies.shopping import shopping
from tests.examples.test_planning_shopping import make_plan

@settings(suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(st.lists(st.integers(min_value=1,max_value=10),min_size=15,max_size=15),st.integers(min_value=0,max_value=20000))
def test_aggregation_matches_sum_then_subtract_oracle(recipe,counts,stock):
    p=make_plan(recipe)
    for slot,n in zip(p.slots,counts):slot.dishes[0].servings=n
    inv=Inventory(lines=[IngredientLine(ingredient='raw rice',amount=stock,unit='g')])
    result=shopping(p,inv,{('rice',1):recipe})[0]
    assert Decimal(result['needed'])==sum(counts)*100
    assert Decimal(result['shortage'])==max(0,sum(counts)*100-stock)
    p.slots=list(reversed(p.slots))
    assert shopping(p,inv,{('rice',1):recipe})[0]==result
