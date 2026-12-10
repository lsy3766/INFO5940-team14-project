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


def test_pantry_custom_ingredient_first_save_and_catalogue_switch(tmp_path,monkeypatch,recipe):
    s,tc,at=local_ui(tmp_path,monkeypatch,recipe)
    try:
        at.run();at.button(key='rail-pantry').click().run()
        # Form widgets defer updates until submit; this selector must rerun immediately.
        assert not at.selectbox(key='stock-choice').proto.form_id
        at.selectbox(key='stock-choice').select('Other ingredient').run()
        assert not at.exception and at.text_input(key='stock-name')
        assert s.inventory.read().version==0
        at.text_input(key='stock-name').set_value('Lentils')
        at.text_input(key='stock-amount').set_value('125')
        next(b for b in at.button if b.label=='Save ingredient').click().run()
        assert not at.exception and not at.error
        stock=s.inventory.read()
        assert stock.version==1
        assert [(x.ingredient,str(x.amount),x.unit) for x in stock.lines]==[('lentils','125','g')]
        at.run();assert s.inventory.read().version==1
        at.selectbox(key='stock-choice').select('raw rice').run()
        assert not any(x.key=='stock-name' for x in at.text_input)
        assert s.inventory.read().version==1
        at.text_input(key='stock-amount').set_value('50')
        next(b for b in at.button if b.label=='Save ingredient').click().run()
        assert not at.exception and not at.error
        assert {x.ingredient:str(x.amount) for x in s.inventory.read().lines}=={'lentils':'125','raw rice':'50'}
        assert s.cooking.history()==[]
    finally:tc.__exit__(None,None,None)


def test_pantry_blank_custom_name_preserves_values_for_retry(tmp_path,monkeypatch,recipe):
    s,tc,at=local_ui(tmp_path,monkeypatch,recipe)
    try:
        at.run();at.button(key='rail-pantry').click().run()
        at.selectbox(key='stock-choice').select('Other ingredient').run()
        at.text_input(key='stock-amount').set_value('25')
        next(b for b in at.button if b.label=='Save ingredient').click().run()
        assert not at.exception and at.error
        assert s.inventory.read().version==0 and s.inventory.read().lines==[]
        assert at.text_input(key='stock-amount').value=='25'
        at.text_input(key='stock-name').set_value('Lentils')
        next(b for b in at.button if b.label=='Save ingredient').click().run()
        assert not at.exception and not at.error
        assert s.inventory.read().version==1
        assert s.inventory.read().lines[0].ingredient=='lentils'
    finally:tc.__exit__(None,None,None)


def test_pantry_row_delete_cancel_confirm_and_rerun(tmp_path,monkeypatch,recipe):
    s,tc,at=local_ui(tmp_path,monkeypatch,recipe)
    try:
        for name,version in [('lentils',0),('raw rice',1)]:
            assert tc.post('/inventory/edits',json={'line':{'ingredient':name,'amount':'125','unit':'g'},'version':version}).status_code==200
        at.run();at.button(key='rail-pantry').click().run()
        assert at.selectbox(key='stock-operation').options==['Set amount','Add amount']
        at.button(key='stock-delete-lentils').click().run()
        assert not at.exception and s.inventory.read().version==2
        assert any('Delete Lentils from your pantry?' in x.value for x in at.markdown)
        at.button(key='stock-delete-cancel').click().run()
        assert s.inventory.read().version==2 and len(s.inventory.read().lines)==2
        at.button(key='stock-delete-lentils').click().run()
        at.button(key='stock-delete-confirm').click().run()
        assert not at.exception and not at.error
        assert [x.ingredient for x in s.inventory.read().lines]==['raw rice']
        version=s.inventory.read().version
        at.run();assert s.inventory.read().version==version and s.cooking.history()==[]
        at.button(key='stock-delete-raw rice').click().run()
        at.button(key='stock-delete-confirm').click().run()
        assert s.inventory.read().lines==[] and not at.exception
        assert any('Your pantry is empty' in x.value for x in at.info)
    finally:tc.__exit__(None,None,None)


def test_pantry_delete_invalidated_by_stock_change(tmp_path,monkeypatch,recipe):
    s,tc,at=local_ui(tmp_path,monkeypatch,recipe)
    try:
        line={'ingredient':'lentils','amount':'125','unit':'g'}
        assert tc.post('/inventory/edits',json={'line':line,'version':0}).status_code==200
        at.run();at.button(key='rail-pantry').click().run()
        at.button(key='stock-delete-lentils').click().run()
        line['amount']='200'
        assert tc.post('/inventory/edits',json={'line':line,'version':1}).status_code==200
        at.button(key='stock-delete-confirm').click().run()
        assert not at.exception
        assert str(s.inventory.read().lines[0].amount)=='200'
        assert s.inventory.read().version==2
        assert not any(b.key=='stock-delete-confirm' for b in at.button)
        assert at.warning
    finally:tc.__exit__(None,None,None)


def test_archive_success_feedback_and_empty_search(tmp_path,monkeypatch,recipe):
    s,tc,at=local_ui(tmp_path,monkeypatch,recipe)
    try:
        at.run();at.button(key='rail-manage-recipes').click().run()
        title=at.selectbox(key='recipe-selection').value['title']
        at.text_input(key='recipe-query').set_value(title).run()
        at.checkbox(key='recipe-archive-review').check().run()
        at.button(key='recipe-archive').click().run()
        assert not at.exception and not at.error
        assert any(x.value=='"'+title+'" has been archived.' for x in at.success)
        assert any(x.value=='No matching recipes.' for x in at.info)
        assert not any(b.key=='recipe-archive' for b in at.button)
        assert not any(w.key=='recipe-selection' for w in at.selectbox)
        assert at.session_state['recipe-archive-review'] is False
        at.run();assert not at.exception and not at.success
        at.button(key='rail-discover').click().run()
        assert not any(b.key=='card-view-rice' for b in at.button)
    finally:tc.__exit__(None,None,None)
