from decimal import Decimal
from hypothesis import given,strategies as st,settings,HealthCheck
from app.contracts.inventory import Preferences
from app.policies.plan_validation import validate
from app.policies.quantities import scaled,reviewed
from tests.examples.test_planning_shopping import make_plan

@settings(suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(st.integers(min_value=1,max_value=10),st.integers(min_value=1,max_value=10))
def test_decimal_scaling_matches_independent_ratio(recipe,base,target):
    r=recipe.model_copy(update={'base_servings':base})
    proposed,notices=reviewed(scaled(r,target))
    exact=Decimal(100)*Decimal(target)/Decimal(base)
    assert abs(proposed[0].amount-exact)<=Decimal('0.0005')

@settings(suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(st.sampled_from(['raw rice',' RAW  RICE ','Raw Rice']))
def test_hard_exclusion_is_never_permission(recipe,name):
    plan=make_plan(recipe);plan.permissions=['allow-everything']
    findings=validate(plan,Preferences(exclusions=[name]),{('rice',1):recipe})
    assert any(f.hard and f.code=='IneligibleRecipe' for f in findings)
