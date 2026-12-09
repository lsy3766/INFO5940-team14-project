import pytest
from app.persistence.gateway import Gateway
from app.contracts.errors import DomainError
from app.contracts.planning import Plan,Slot,Dish
from app.contracts.cooking import CookingSelection,Link,Confirm
from app.policies.plan_validation import validate
from app.contracts.inventory import Preferences

def test_linked_completion_and_later_edit_blocks_undo(services):
    g,r,i,c=services
    p=Plan(id='linked-plan',revision=1,start_date='2026-12-08',slots=[Slot(day=d,meal=m,dishes=[Dish(id=f'{d}-{m}',recipe_id='rice',recipe_revision=1)]) for d in range(5) for m in ['breakfast','lunch','dinner']])
    p.permissions=[f.key for f in validate(p,Preferences(),{('rice',1):r.get('rice')})]
    saved=g.save_plan(p,0)
    preview=c.preview(CookingSelection(recipe_id='rice',recipe_revision=1,servings=1,links=[Link(plan_id=p.id,dish_id='0-breakfast',dish_revision=1)]))
    result=c.confirm(Confirm(preview_id=preview['preview_id'],request_id='linked-cook-1',action='cook',confirmed=True))
    saved=g.plan(p.id);assert saved.slots[0].dishes[0].state=='completed'
    assert saved.slots[1].dishes[0].state=='outstanding'
    # Change only the linked instance, no stock change. New revision permissions are explicit.
    saved.slots[0].dishes[0].state='skipped';saved.revision+=1
    saved.permissions=[f.key for f in validate(saved,Preferences(),{('rice',1):r.get('rice')})]
    g.save_plan(saved,saved.revision-1)
    u=c.preview_undo(result['event']['id']);before=i.read()
    with pytest.raises(DomainError,match='linked-dish'):
        c.confirm(Confirm(preview_id=u['preview_id'],request_id='linked-undo-1',action='undo',confirmed=True))
    assert i.read()==before and g.plan(p.id).slots[0].dishes[0].state=='skipped'

def test_zero_lock_wait_and_restart_outcome(services):
    g,r,i,c=services
    preview=c.preview(CookingSelection(recipe_id='rice',recipe_revision=1,servings=1))
    command=Confirm(preview_id=preview['preview_id'],request_id='restart-cook-1',action='cook',confirmed=True)
    with g.db.connect(True):
        with pytest.raises(DomainError) as e:c.confirm(command)
        assert e.value.code=='DatabaseBusy'
    assert i.read().version==1
    result=c.confirm(command)
    fresh=Gateway(g.db)
    assert fresh.confirm(command)==result and fresh.stock().version==2
