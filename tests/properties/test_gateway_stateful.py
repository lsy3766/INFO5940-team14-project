from tempfile import TemporaryDirectory
from pathlib import Path
from decimal import Decimal
from hypothesis import strategies as st,settings
from tests.strategies.commands import stock_corrections
from hypothesis.stateful import RuleBasedStateMachine,rule,invariant
from app.persistence.database import Database
from app.persistence.gateway import Gateway
from app.contracts.recipes import IngredientLine,Recipe,Provenance
from app.contracts.cooking import CookingSelection,Confirm
from app.recipes.service import RecipeService
from app.inventory.service import InventoryService
from app.cooking.service import CookingService

class StockMachine(RuleBasedStateMachine):
    def __init__(self):
        super().__init__();self.tmp=TemporaryDirectory();db=Database(Path(self.tmp.name)/'state.sqlite3');db.initialize()
        self.g=Gateway(db);self.r=RecipeService(self.g);self.i=InventoryService(self.g);self.c=CookingService(self.g,self.r,self.i)
        recipe=Recipe(id='rice',revision=1,title='Fictional fixture',base_servings=1,ingredients=[IngredientLine(ingredient='rice',amount=1,unit='g')],instructions=['Test fixture'],meals=['lunch'],cuisine='Chinese',minutes=1,role='main',family='rice',provenance=Provenance(source='fixture://only',retrieved='2026-12-08',reviewed=True,permission_evidence='Fixture only'))
        self.r.save(recipe,0);self.balance=Decimal(0);self.version=0;self.commands=[];self.cooked=0;self.counter=0;self.undone=set();self.compensations=0
    @rule(amount=stock_corrections)
    def edit(self,amount):
        self.i.edit(IngredientLine(ingredient='rice',amount=amount,unit='g'),self.version)
        self.balance=Decimal(amount);self.version+=1
    @rule()
    def cook_or_reject(self):
        p=self.c.preview(CookingSelection(recipe_id='rice',recipe_revision=1,servings=1));self.counter+=1
        command=Confirm(preview_id=p['preview_id'],request_id=f'generated-{self.counter}',action='cook',confirmed=True)
        if self.balance>=1:
            result=self.c.confirm(command);self.commands.append((command,result));self.balance-=1;self.version+=1;self.cooked+=1
        else:
            from app.contracts.errors import DomainError
            try:self.c.confirm(command)
            except DomainError:pass
            else:assert False,'Insufficient stock accepted'
    @rule()
    def replay(self):
        if self.commands:
            command,result=self.commands[-1];assert self.c.confirm(command)==result
    @rule()
    def undo_or_reject(self):
        if not self.commands:return
        original=self.commands[-1][1]['event'];event_id=original['id']
        preview=self.c.preview_undo(event_id);self.counter+=1
        command=Confirm(preview_id=preview['preview_id'],request_id=f'undo-generated-{self.counter}',action='undo',confirmed=True)
        safe=self.version==original['post_version'] and event_id not in self.undone
        if safe:
            result=self.c.confirm(command);self.balance+=1;self.version+=1;self.undone.add(event_id);self.compensations+=1
            assert self.c.confirm(command)==result
        else:
            from app.contracts.errors import DomainError
            try:self.c.confirm(command)
            except DomainError:pass
            else:assert False,'Unsafe undo accepted'
    @invariant()
    def agrees_with_reference_after_each_command(self):
        stock=self.i.read();actual=sum(x.amount for x in stock.lines)
        assert actual==self.balance and stock.version==self.version and actual>=0
        assert len(self.c.history())==self.cooked+self.compensations
    def teardown(self):self.tmp.cleanup()

TestStockMachine=StockMachine.TestCase
TestStockMachine.settings=settings(max_examples=20,stateful_step_count=20,deadline=None,print_blob=True)

from hypothesis import given
from app.contracts.planning import Plan,Slot,Dish
from app.contracts.inventory import Preferences
from app.policies.plan_validation import validate

@given(st.lists(st.sampled_from(['cook','skip','undo','replay','stock_edit']),max_size=20))
@settings(max_examples=25,deadline=None,print_blob=True)
def test_linked_dish_command_sequences_match_reference(commands):
    from app.contracts.cooking import Link
    from app.contracts.errors import DomainError
    with TemporaryDirectory() as tmp:
        db=Database(Path(tmp)/'linked.sqlite3');db.initialize();g=Gateway(db);r=RecipeService(g);i=InventoryService(g);c=CookingService(g,r,i)
        recipe=Recipe(id='fixture',revision=1,title='Generated linked fixture',base_servings=1,ingredients=[IngredientLine(ingredient='rice',amount=1,unit='g')],instructions=['Fictional only.'],meals=['breakfast','lunch','dinner'],cuisine='Chinese',minutes=1,role='main',family='fixture',provenance=Provenance(source='fixture://linked',retrieved='2026-12-08',reviewed=True,permission_evidence='Fictional fixture, not corpus'))
        r.save(recipe,0);i.edit(IngredientLine(ingredient='rice',amount=100,unit='g'),0)
        p=Plan(id='linked',revision=1,start_date='2026-12-08',slots=[Slot(day=d,meal=m,dishes=[Dish(id=f'{d}-{m}',recipe_id='fixture',recipe_revision=1)]) for d in range(5) for m in ['breakfast','lunch','dinner']])
        p.permissions=[x.key for x in validate(p,Preferences(),{('fixture',1):recipe})];g.save_plan(p,0)
        balance=Decimal(100);version=1;state='outstanding';dish_revision=1;events=0;last=None;last_undone=False
        for index,name in enumerate(commands):
            if name=='cook' and state=='outstanding' and balance>=1:
                preview=c.preview(CookingSelection(recipe_id='fixture',recipe_revision=1,servings=1,links=[Link(plan_id='linked',dish_id='0-breakfast',dish_revision=dish_revision)]))
                command=Confirm(preview_id=preview['preview_id'],request_id=f'linked-{index:04}',action='cook',confirmed=True)
                result=c.confirm(command);balance-=1;version+=1;events+=1;state='completed';dish_revision+=1;last=(command,result,version,dish_revision);last_undone=False
            elif name=='skip':
                p=g.plan('linked');expected=p.revision;p.revision+=1;p.draft_id=f'draft-{index}'
                p.slots[0].dishes[0].state='skipped';p.permissions=[];p.permissions=[x.key for x in validate(p,Preferences(),{('fixture',1):recipe})]
                g.save_plan(p,expected)
                if state!='skipped':dish_revision+=1
                state='skipped'
            elif name=='stock_edit':
                i.edit(IngredientLine(ingredient='rice',amount=100,unit='g'),version);balance=Decimal(100);version+=1
            elif name=='replay' and last:
                assert c.confirm(last[0])==last[1]
            elif name=='undo' and last:
                preview=c.preview_undo(last[1]['event']['id'])
                command=Confirm(preview_id=preview['preview_id'],request_id=f'undo-{index:04}',action='undo',confirmed=True)
                safe=not last_undone and version==last[2] and state=='completed' and dish_revision==last[3]
                if safe:
                    result=c.confirm(command);balance+=1;version+=1;events+=1;state='outstanding';dish_revision+=1;last_undone=True
                    assert c.confirm(command)==result
                else:
                    try:c.confirm(command)
                    except DomainError:pass
                    else:assert False,'Unsafe generated undo was accepted'
            stock=i.read();dish=g.plan('linked').slots[0].dishes[0]
            assert sum(q.amount for q in stock.lines)==balance and stock.version==version
            assert dish.state==state and dish.revision==dish_revision and len(c.history())==events
