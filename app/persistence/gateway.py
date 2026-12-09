import json
from decimal import Decimal
from datetime import datetime,timezone
from app.contracts.common import new_id
from app.contracts.errors import require, DomainError
from app.contracts.inventory import Preferences, Inventory
from app.contracts.recipes import Recipe,IngredientLine
from app.contracts.planning import Plan
from app.policies.quantities import totals,canonical
from app.policies.cooking_guards import sufficient
from app.policies.eligibility import allowed,eligible


def dump(value):
    return json.dumps(value,sort_keys=True,separators=(",",":"),default=str)

class Gateway:
    def __init__(self,db,fault=lambda point:None):
        self.db,self.fault=db,fault
    def _read(self,c,kind,id):
        row=c.execute("SELECT d.body FROM documents d JOIN heads h ON d.kind=h.kind AND d.id=h.id AND d.revision=h.revision WHERE d.kind=? AND d.id=?",(kind,id)).fetchone()
        return json.loads(row[0]) if row else None
    def _put(self,c,kind,id,body,expected):
        old=self._read(c,kind,id)
        require((old['revision'] if old else 0)==expected,"RevisionConflict","Saved data changed; reload and review again.")
        revision=expected+1
        body=dict(body,revision=revision)
        c.execute("INSERT INTO documents VALUES(?,?,?,?)",(kind,id,revision,dump(body)))
        c.execute("INSERT INTO heads VALUES(?,?,?) ON CONFLICT(kind,id) DO UPDATE SET revision=excluded.revision",(kind,id,revision))
        return body
    def profile(self):
        with self.db.connect() as c:return Preferences.model_validate(self._read(c,'profile','local') or Preferences().model_dump())
    def save_profile(self,p):
        with self.db.connect(True) as c:return Preferences.model_validate(self._put(c,'profile','local',p.model_dump(mode='json'),p.revision))
    def _stock(self,c):
        version=c.execute("SELECT value FROM meta WHERE key='stock'").fetchone()[0]
        return Inventory(version=version,lines=[IngredientLine(ingredient=r['ingredient'],unit=r['unit'],amount=r['amount']) for r in c.execute("SELECT * FROM stock ORDER BY ingredient")])
    def stock(self):
        with self.db.connect() as c:return self._stock(c)
    def _balance(self,c,amounts):
        c.execute("DELETE FROM stock")
        c.executemany("INSERT INTO stock VALUES(?,?,?)",[(name,unit,str(amount)) for (name,unit),amount in amounts.items()])
        c.execute("UPDATE meta SET value=value+1 WHERE key='stock'")
    def edit_stock(self,line,version,remove=False,add=False):
        line=canonical(line,actual=True)
        with self.db.connect(True) as c:
            stock=self._stock(c)
            require(stock.version==version,"RevisionConflict","Inventory changed; reload first.")
            amounts=totals(stock.lines)
            require(not (remove and add),'InvalidInput','Choose either remove or add.')
            if add:
                require(not any(k[0]==line.ingredient and k[1]!=line.unit for k in amounts),'UnsupportedUnit','Cannot add an incompatible stock dimension.')
                line=line.model_copy(update={'amount':amounts.get((line.ingredient,line.unit),Decimal(0))+line.amount})
            amounts={k:v for k,v in amounts.items() if k[0]!=line.ingredient}
            if not remove:amounts[(line.ingredient,line.unit)]=line.amount
            self._balance(c,amounts)
            return self._stock(c)
    def recipe(self,id,revision=None):
        with self.db.connect() as c:
            if revision is None:body=self._read(c,'recipe',id)
            else:
                row=c.execute("SELECT body FROM documents WHERE kind='recipe' AND id=? AND revision=?",(id,revision)).fetchone();body=json.loads(row[0]) if row else None
            require(body is not None,"NotFound","Recipe not found.")
            current=self._read(c,'recipe',id)
            return Recipe.model_validate(dict(body,archived=current['archived']))
    def recipes(self):
        with self.db.connect() as c:
            return [Recipe.model_validate(json.loads(r[0])) for r in c.execute("SELECT d.body FROM documents d JOIN heads h ON d.kind=h.kind AND d.id=h.id AND d.revision=h.revision WHERE d.kind='recipe' ORDER BY d.id")]
    def catalog_version(self):
        with self.db.connect() as c:return c.execute("SELECT value FROM meta WHERE key='catalog'").fetchone()[0]
    def save_recipe(self,recipe,expected):
        with self.db.connect(True) as c:
            body=self._put(c,'recipe',recipe.id,recipe.model_dump(mode='json'),expected)
            c.execute("UPDATE meta SET value=value+1 WHERE key='catalog'")
            return Recipe.model_validate(body)
    def plan(self,id):
        with self.db.connect() as c:
            body=self._read(c,'plan',id);require(body is not None,'NotFound','Plan not found.');return Plan.model_validate(body)
    def plans(self):
        with self.db.connect() as c:return [Plan.model_validate(self._read(c,'plan',r[0])) for r in c.execute("SELECT id FROM heads WHERE kind='plan'")]
    def save_plan(self,plan,expected):
        from app.policies.plan_validation import validate
        with self.db.connect(True) as c:
            profile=Preferences.model_validate(self._read(c,'profile','local') or Preferences().model_dump())
            recipes={}
            for slot in plan.slots:
                for d in slot.dishes:
                    row=c.execute("SELECT body FROM documents WHERE kind='recipe' AND id=? AND revision=?",(d.recipe_id,d.recipe_revision)).fetchone()
                    if row:
                        body=json.loads(row[0]);head=self._read(c,'recipe',d.recipe_id);recipes[(d.recipe_id,d.recipe_revision)]=Recipe.model_validate(dict(body,archived=head['archived']))
            findings=validate(plan,profile,recipes)
            require(not findings,'InvalidPlan','Resolve all plan findings and exact permissions before saving.')
            old=self._read(c,'plan',plan.id)
            if old:
                before={d['id']:d for s in old['slots'] for d in s['dishes']}
                for slot in plan.slots:
                    for d in slot.dishes:
                        prior=before.get(d.id)
                        if prior:
                            require(d.state!='completed' or prior['state']=='completed','InvalidPlan','Only linked cooking confirmation may complete dishes.')
                            comparable=d.model_dump(mode='json');comparable['revision']=prior['revision']
                            d.revision=prior['revision']+(comparable!=prior)
                        else:require(d.state!='completed','InvalidPlan','New dishes cannot already be cooked.')
            else:require(all(d.state!='completed' for s in plan.slots for d in s.dishes),'InvalidPlan','New dishes cannot already be cooked.')
            return Plan.model_validate(self._put(c,'plan',plan.id,plan.model_dump(mode='json'),expected))
    def preview(self,action,body):
        id=new_id()
        with self.db.connect(True) as c:c.execute("INSERT INTO previews VALUES(?,?,?)",(id,action,dump(body)))
        return dict(body,preview_id=id)
    def events(self):
        with self.db.connect() as c:return [json.loads(r[0]) for r in c.execute("SELECT body FROM events ORDER BY rowid DESC")]
    def outcome(self,id):
        with self.db.connect() as c:
            row=c.execute("SELECT result FROM outcomes WHERE id=?",(id,)).fetchone();require(row is not None,'NotFound','No successful outcome is recorded.');return json.loads(row[0])
    def _links(self,c,links):
        output=[]
        for link in links:
            p=self._read(c,'plan',link['plan_id']);require(p is not None,'LinkedDishConflict','Linked plan is missing.')
            d=next((d for s in p['slots'] for d in s['dishes'] if d['id']==link['dish_id']),None)
            require(d is not None,'LinkedDishConflict','Linked dish is missing.')
            output.append((p,d,link))
        require(len({(x[2]['plan_id'],x[2]['dish_id']) for x in output})==len(output),'LinkedDishConflict','Duplicate dish links are not allowed.')
        return output
    def _save_link_states(self,c,changes):
        plans={}
        for plan_id,dish_id,state in changes:
            if plan_id not in plans:plans[plan_id]=self._read(c,'plan',plan_id)
            for s in plans[plan_id]['slots']:
                for i,d in enumerate(s['dishes']):
                    if d['id']==dish_id:s['dishes'][i]=state
        for id,p in plans.items():self._put(c,'plan',id,p,p['revision'])
    def confirm(self,command):
        with self.db.connect(True) as c:
            identity=command.action+':'+command.preview_id
            prior=c.execute("SELECT * FROM outcomes WHERE id=?",(command.request_id,)).fetchone()
            if prior:
                require(prior['action']==command.action and prior['fingerprint']==identity,'IdempotencyConflict','Request ID already belongs to another intent.')
                return json.loads(prior['result'])
            row=c.execute("SELECT action,body FROM previews WHERE id=?",(command.preview_id,)).fetchone()
            require(row is not None and row['action']==command.action,'InvalidInput','Preview does not match this action.')
            p=json.loads(row['body']);stock=self._stock(c)
            require(stock.version==p['stock_version'],'StalePreview','Inventory changed; review a new preview.')
            changes=[]
            if command.action=='cook':
                rrow=c.execute("SELECT body FROM documents WHERE kind='recipe' AND id=? AND revision=?",(p['recipe']['id'],p['recipe']['revision'])).fetchone()
                head=self._read(c,'recipe',p['recipe']['id'])
                require(rrow is not None and head['revision']==p['recipe']['revision'],'StalePreview','Recipe changed; review a new preview.')
                recipe=Recipe.model_validate(dict(json.loads(rrow[0]),archived=head['archived']))
                profile=Preferences.model_validate(self._read(c,'profile','local') or Preferences().model_dump())
                require(sorted(profile.exclusions)==p['exclusions'] and allowed(recipe,profile.exclusions),'StalePreview','Eligibility or exclusions changed.')
                actual=[IngredientLine.model_validate(x) for x in p['actual']]
                used,balances=sufficient(actual,stock)
                event_id=new_id();links=[]
                for plan,d,link in self._links(c,p['links']):
                    require(d==link['before'] and d['state']=='outstanding','LinkedDishConflict','Linked dish was changed.')
                    after=dict(d,state='completed',event_id=event_id,revision=d['revision']+1)
                    changes.append((plan['id'],d['id'],after));links.append(dict(plan_id=plan['id'],dish_id=d['id'],before=d,after=after))
                amounts={k:v-used.get(k,Decimal(0)) for k,v in balances.items()}
                event={'id':event_id,'kind':'cook','recipe':p['recipe'],'actual':p['actual'],'links':links,'post_version':stock.version+1,'servings':p['servings'],'recorded':datetime.now(timezone.utc).isoformat()}
                original=None
            else:
                erow=c.execute("SELECT body FROM events WHERE id=?",(p['event_id'],)).fetchone();require(erow is not None,'NotFound','Original event missing.')
                event0=json.loads(erow[0]);require(event0['kind']=='cook','UnsafeUndo','Only original cooking events may be undone.')
                require(c.execute("SELECT id FROM events WHERE original=?",(event0['id'],)).fetchone() is None,'AlreadyUndone','Original event already compensated.')
                require(stock.version==event0['post_version'],'UnsafeUndo','Later stock changes block this undo; use a separately confirmed manual correction.')
                for plan,d,link in self._links(c,event0['links']):
                    require(d==link['after'],'UnsafeUndo','Later linked-dish edits block the entire undo.')
                    changes.append((plan['id'],d['id'],dict(link['before'],revision=d['revision']+1)))
                amounts=totals(stock.lines)
                for key,value in totals([IngredientLine.model_validate(x) for x in event0['actual']]).items():amounts[key]=amounts.get(key,Decimal(0))+value
                event={'id':new_id(),'kind':'undo','original':event0['id'],'post_version':stock.version+1,'actual':event0['actual'],'recorded':datetime.now(timezone.utc).isoformat()};original=event0['id']
            self._balance(c,amounts);self.fault('stock')
            self._save_link_states(c,changes);self.fault('links')
            c.execute("INSERT INTO events VALUES(?,?,?)",(event['id'],original,dump(event)));self.fault('event')
            result={'event':event,'stock_version':stock.version+1}
            c.execute("INSERT INTO outcomes VALUES(?,?,?,?)",(command.request_id,command.action,identity,dump(result)));self.fault('outcome')
            return result
