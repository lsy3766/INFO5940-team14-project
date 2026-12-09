from hypothesis import given,strategies as st
from app.orchestration.tools import Tools
from app.orchestration.traces import Trace
from app.preferences.service import PreferencesService
from app.planning.service import PlanningService
from hypothesis import settings,HealthCheck

@settings(suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(st.sampled_from(['confirm','save_plan','undo','edit_stock','exec','__import__']),st.dictionaries(st.sampled_from(['confirmed','amount','code']),st.booleans(),max_size=3))
def test_unknown_tools_have_no_writes(services,name,args):
    g,r,i,c=services;before=i.read();prefs=PreferencesService(g)
    tools=Tools(prefs,i,r,PlanningService(g,prefs,r,i),Trace(),'2026-12-08')
    assert tools.dispatch(name,args)['error']=='ToolRejected'
    assert i.read()==before and c.history()==[] and g.plans()==[]

from app.orchestration.tools import ValidateArgs
@given(st.integers(min_value=1,max_value=10))
def test_native_tool_payload_roundtrip_for_structured_plan(diners):
    payload=ValidateArgs.model_validate({'slots':[{'day':d,'meal':m,'dishes':[{'recipe_id':'fictional-source-id','servings':diners}]} for d in range(5) for m in ['breakfast','lunch','dinner']]})
    assert ValidateArgs.model_validate_json(payload.model_dump_json())==payload


@given(st.permutations(list(range(8))))
def test_day_retrieval_guidance_only_uses_eligible_candidates_with_disjoint_adjacent_families(order):
    from app.orchestration.planner import day_candidate_guidance
    records=[{'id':str(i),'family':'family-'+str(i),'role':'main','meals':['breakfast','lunch','dinner'],'minutes':10} for i in order]
    prefs={m+'_minutes':15 for m in ['breakfast','lunch','dinner']}
    pools=day_candidate_guidance(records,prefs)
    lookup={r['id']:r for r in records}
    for day in range(5):
        selected={rid for ids in pools[str(day)].values() for rid in ids}
        assert selected<=lookup.keys()
        assert all(lookup[rid]['minutes']<=15 for rid in selected)
        if day:
            previous={lookup[rid]['family'] for ids in pools[str(day-1)].values() for rid in ids}
            assert not previous&{lookup[rid]['family'] for rid in selected}
    assert day_candidate_guidance([],prefs)=={}
