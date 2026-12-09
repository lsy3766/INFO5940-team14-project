import pytest
from app.contracts.cooking import CookingSelection,Confirm
from app.contracts.errors import DomainError
from app.contracts.recipes import IngredientLine

def command(preview,request='request-0001',action='cook'):
    return Confirm(preview_id=preview['preview_id'],request_id=request,action=action,confirmed=True)

def test_confirm_replay_undo(services):
    g,r,i,c=services
    p=c.preview(CookingSelection(recipe_id='rice',recipe_revision=1,servings=1))
    assert i.read().lines[0].amount==1000
    result=c.confirm(command(p));assert i.read().lines[0].amount==900
    assert c.confirm(command(p))==result and len(c.history())==1
    undo=c.preview_undo(result['event']['id'])
    c.confirm(command(undo,'request-undo-1','undo'))
    assert i.read().lines[0].amount==1000 and len(c.history())==2
    c.confirm(command(undo,'request-undo-1','undo'));assert len(c.history())==2

def test_replay_after_stock_change_and_collision(services):
    g,r,i,c=services;p=c.preview(CookingSelection(recipe_id='rice',recipe_revision=1,servings=1))
    result=c.confirm(command(p));i.edit(IngredientLine(ingredient='raw rice',amount=850,unit='g'),i.read().version)
    assert c.confirm(command(p))==result and i.read().lines[0].amount==850
    other=c.preview(CookingSelection(recipe_id='rice',recipe_revision=1,servings=1))
    with pytest.raises(DomainError,match='Request ID'):c.confirm(command(other))
    u=c.preview_undo(result['event']['id'])
    with pytest.raises(DomainError):c.confirm(command(u,'request-undo-2','undo'))
    assert i.read().lines[0].amount==850

@pytest.mark.parametrize('point',['stock','links','event','outcome'])
def test_atomic_failure(services,point):
    g,r,i,c=services;p=c.preview(CookingSelection(recipe_id='rice',recipe_revision=1,servings=1))
    def fault(name):
        if name==point:raise RuntimeError('injected failure')
    g.fault=fault
    with pytest.raises(RuntimeError):c.confirm(command(p))
    assert i.read().lines[0].amount==1000 and c.history()==[] and i.read().version==1

def test_actual_preview_before_after_and_numeric_shortage(services):
    g,r,i,c=services
    i.edit(IngredientLine(ingredient='raw rice',amount=500,unit='g'),i.read().version)
    p=c.preview(CookingSelection(recipe_id='rice',recipe_revision=1,servings=3,actual=[IngredientLine(ingredient='raw rice',amount=250,unit='g')]))
    assert p['balance_preview'][0]['after_if_sufficient']=='250' and i.read().lines[0].amount==500
    result=c.confirm(command(p));assert i.read().lines[0].amount==250
    i.edit(IngredientLine(ingredient='raw rice',amount=100,unit='g'),i.read().version)
    bad=c.preview(CookingSelection(recipe_id='rice',recipe_revision=1,servings=1,actual=[IngredientLine(ingredient='raw rice',amount=150,unit='g')]))
    assert bad['balance_preview'][0]['shortage']=='50'
    with pytest.raises(DomainError,match='shortage 50'):c.confirm(command(bad,'request-insufficient'))
    good=c.preview(CookingSelection(recipe_id='rice',recipe_revision=1,servings=1,actual=[IngredientLine(ingredient='raw rice',amount=80,unit='g')]))
    c.confirm(command(good,'request-corrected'));assert i.read().lines[0].amount==20

def test_stale_then_fresh_preview(services):
    g,r,i,c=services;p=c.preview(CookingSelection(recipe_id='rice',recipe_revision=1,servings=1))
    i.edit(IngredientLine(ingredient='raw rice',amount=500,unit='g'),i.read().version)
    with pytest.raises(DomainError) as e:c.confirm(command(p))
    assert e.value.code=='StalePreview' and i.read().lines[0].amount==500
    fresh=c.preview(CookingSelection(recipe_id='rice',recipe_revision=1,servings=1));c.confirm(command(fresh,'request-fresh'))
    assert i.read().lines[0].amount==400
