import asyncio
from types import SimpleNamespace
import pytest
from google.genai import types
from app.contracts.errors import DomainError
from app.orchestration.budget import Budget
from app.orchestration.planner import Planner
from app.preferences.service import PreferencesService
from app.planning.service import PlanningService
from app.adapters.provider import GeminiProvider

def test_call_and_deadline_budget():
    now=[0];b=Budget(clock=lambda:now[0]);assert b.next_call()==60
    now[0]=90;assert b.next_call()==30;assert b.next_call()==30
    with pytest.raises(DomainError):b.next_call()
    b=Budget(clock=lambda:now[0]);b.revise()
    with pytest.raises(DomainError):b.revise()
    now[0]+=121
    with pytest.raises(DomainError):b.remaining()

def test_tool_driven_proposal_never_saves(services,recipe):
    g,r,i,c=services;other=recipe.model_copy(deep=True);other.id='other';other.family='other';r.save(other,0)
    prefs=PreferencesService(g);planning=PlanningService(g,prefs,r,i)
    slots=[{'day':d,'meal':m,'dishes':[{'recipe_id':'rice' if d%2==0 else 'other','servings':1}]} for d in range(5) for m in ['breakfast','lunch','dinner']]
    class Fake:
        async def turn(self,contents,schemas,timeout):
            assert timeout<=60
            return types.Content(role='model',parts=[types.Part(function_call=types.FunctionCall(name='validate_plan',args={'slots':slots}))])
    before=i.read();result=asyncio.run(Planner(Fake(),prefs,i,r,planning).propose('five days','2026-12-08'))
    assert result['status']=='valid_proposal' and len(result['draft']['slots'])==15
    assert i.read()==before and planning.list()==[] and c.history()==[]
    assert {t['tool'] for t in result['trace']} >= {'read_inventory','retrieve_recipes','validate_plan'}

def test_sdk_cancellation_closes_client(monkeypatch):
    closed=[];attempts=[]
    class Client:
        def __init__(self,**kwargs):
            attempts.append(kwargs['http_options'].retry_options.attempts)
            self.aio=SimpleNamespace(models=SimpleNamespace(generate_content=self.generate),aclose=self.close)
        async def generate(self,**kwargs):await asyncio.sleep(100)
        async def close(self):closed.append(True)
    monkeypatch.setattr('app.adapters.provider.genai.Client',Client)
    with pytest.raises(DomainError) as e:asyncio.run(GeminiProvider('fictional').turn([],[],0.01))
    assert e.value.code=='Timeout' and attempts==[1] and closed==[True]

def test_parallel_redundant_validation_does_not_exceed_revision_budget(services,recipe):
    g,r,i,c=services;other=recipe.model_copy(deep=True);other.id='other';other.family='other';r.save(other,0)
    prefs=PreferencesService(g);planning=PlanningService(g,prefs,r,i)
    slots=[{'day':d,'meal':m,'dishes':[{'recipe_id':'rice' if d%2==0 else 'other','servings':1}]} for d in range(5) for m in ['breakfast','lunch','dinner']]
    class Fake:
        async def turn(self,*args):
            return types.Content(role='model',parts=[types.Part(function_call=types.FunctionCall(name='validate_plan',args={'slots':slots})) for _ in range(3)])
    before=i.read();result=asyncio.run(Planner(Fake(),prefs,i,r,planning).propose('five days','2026-12-08'))
    assert result['status']=='valid_proposal' and i.read()==before
    assert sum(t['tool']=='validate_plan' and 'valid' in t['result'] for t in result['trace'])==1

def test_provider_failure_retains_safe_session_trace(services):
    g,r,i,c=services;prefs=PreferencesService(g);planning=PlanningService(g,prefs,r,i)
    class Failed:
        async def turn(self,*args):raise DomainError('ModelUnavailable','Controlled failure without provider headers.')
    with pytest.raises(DomainError) as e:asyncio.run(Planner(Failed(),prefs,i,r,planning).propose('test','2026-12-08'))
    assert {t['tool'] for t in e.value.trace}>={'read_inventory','retrieve_recipes'}
    assert i.read().version==1 and g.plans()==[]
