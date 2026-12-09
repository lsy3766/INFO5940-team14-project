from pathlib import Path
from fastapi.testclient import TestClient
from streamlit.testing.v1 import AppTest
from app.api import create_app
from app.bootstrap import build
from app.config import Config


def local_ui(tmp_path,monkeypatch,recipe):
    s=build(Config(db_path=str(tmp_path/'ui.sqlite3'),api_key=''))
    s.recipes.save(recipe,0)
    tc=TestClient(create_app(s));tc.__enter__()
    class LocalClient:
        def __init__(self,**kwargs):pass
        def __enter__(self):return self
        def __exit__(self,*args):pass
        def request(self,method,path,json=None):return tc.request(method,path,json=json)
    monkeypatch.setattr('httpx.Client',LocalClient)
    return s,tc,AppTest.from_file(Path('app/ui.py').resolve(),default_timeout=30)


def test_icon_rail_preferences_and_cancelled_cooking(tmp_path,monkeypatch,recipe):
    s,tc,at=local_ui(tmp_path,monkeypatch,recipe)
    try:
        at.run();assert not at.exception and at.title[0].value=='Discover'
        assert at.button(key='card-add-rice') and at.button(key='card-view-rice')
        at.session_state['trace']=[{'tool':'retrieve_recipes','arguments':{'query':'rice'},'result':{'count':1}}]
        at.run()
        assert not at.exception and not at.json and not at.code
        assert any('Found 1 eligible recipe' in x.value for x in at.text)
        at.button(key='rail-preferences').click().run();assert not at.exception
        at.number_input(key='preferences-diners').set_value(3)
        next(b for b in at.button if b.label=='Save preferences').click().run()
        assert not at.exception and s.preferences.read().diners==3 and len(at.success)==0
        at.button(key='rail-discover').click().run()
        at.button(key='card-cook-rice').click().run();assert not at.exception
        assert at.dataframe and s.inventory.read().version==0
        at.button(key='cook-preview-button').click().run()
        assert not at.exception and at.button(key='cook-confirm').disabled
        at.button(key='cook-cancel').click().run()
        assert not at.exception and s.inventory.read().version==0 and s.cooking.history()==[]
        at.button(key='rail-manage-recipes').click().run();assert not at.exception
    finally:tc.__exit__(None,None,None)


def test_card_add_manual_plan_and_explicit_skip_save(tmp_path,monkeypatch,recipe):
    s,tc,at=local_ui(tmp_path,monkeypatch,recipe)
    try:
        at.run();at.button(key='card-add-rice').click().run();assert not at.exception
        at.button(key='add-confirm').click().run();assert not at.exception
        assert len(at.session_state['draft']['slots'][0]['dishes'])==1
        assert s.planning.list()==[] and s.inventory.read().version==0
        at.button(key='rail-my-plan').click().run();assert not at.exception
        assert at.button(key='plan-save').disabled
        at.button(key='skip-unplanned').click().run();assert not at.exception
        assert not at.button(key='plan-save').disabled
        at.button(key='plan-save').click().run();assert not at.exception
        saved=s.planning.list();assert len(saved)==1 and sum(slot.skipped for slot in saved[0].slots)==14
        assert s.inventory.read().version==0 and s.cooking.history()==[]
    finally:tc.__exit__(None,None,None)


def test_planning_activity_uses_readable_summaries():
    from app.ui import planning_activity_summary
    rows=planning_activity_summary([
        {'tool':'read_preferences','arguments':{},'result':{'diners':2}},
        {'tool':'retrieve_recipes','arguments':{'query':'rice'},'result':{'count':3}},
        {'tool':'validate_plan','arguments':{'slots':15},'result':{'valid':False,'findings':[{'message':'Choose a dinner.'}]}},
    ])
    assert rows[0][0]=='1. Checked your preferences'
    assert rows[1][1]=='Found 3 eligible recipes in your library.'
    assert rows[2][1]=='1 item needs review before saving. Choose a dinner.'
    assert all('{' not in title+detail for title,detail in rows)
