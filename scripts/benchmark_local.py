"""Reproducible local workload; execute in Build and Test, isolated from user data."""
import json,platform,tempfile,time,statistics
from pathlib import Path
from app.config import Config
from app.bootstrap import build
from app.contracts.recipes import Recipe,IngredientLine
from app.contracts.cooking import CookingSelection,Confirm
from app.contracts.common import new_id
from app.contracts.planning import Plan,Slot,Dish

def run():
    with tempfile.TemporaryDirectory() as tmp:
        start=time.perf_counter();s=build(Config(db_path=str(Path(tmp)/'bench.sqlite3'),api_key=''))
        records=[Recipe.model_validate(x) for x in json.loads(Path('data/recipes/catalog.json').read_text())]
        for r in records:s.recipes.save(r,0)
        r=next(x for x in records if x.id=='orc-plwb-31729')
        from app.policies.quantities import canonical
        for line in r.ingredients:
            q=canonical(line);q.amount=1000000;s.inventory.edit(q,s.inventory.read().version)
        for n in range(100-len(r.ingredients)):s.inventory.edit(IngredientLine(ingredient=f'fictional benchmark ingredient {n}',amount=1000,unit='g'),s.inventory.read().version)
        def cook():
            p=s.cooking.preview(CookingSelection(recipe_id=r.id,recipe_revision=r.revision,servings=1))
            return s.cooking.confirm(Confirm(preview_id=p['preview_id'],request_id=new_id(),action='cook',confirmed=True))
        for _ in range(100):cook()
        plan=Plan(id='fictional-benchmark-plan',revision=1,start_date='2026-12-08',slots=[Slot(day=d,meal=m,dishes=[Dish(id=f'{d}-{m}',recipe_id=(q:=next(x for x in records if m in x.meals)).id,recipe_revision=q.revision)]) for d in range(5) for m in ['breakfast','lunch','dinner']])
        plan.permissions=[f.key for f in s.planning.validate(plan) if not f.hard]
        saved=s.planning.save(plan,0)
        cold=time.perf_counter()-start
        def edit():
            stock=s.inventory.read();return s.inventory.edit(IngredientLine(ingredient='fictional benchmark ingredient 0',amount=1000,unit='g'),stock.version)
        def save_profile():return s.preferences.save(s.preferences.read())
        def save_plan():
            p=s.planning.get(saved.id);expected=p.revision;p.revision+=1;p.draft_id=new_id();p.permissions=[];p.permissions=[f.key for f in s.planning.validate(p) if not f.hard];return s.planning.save(p,expected)
        def undo():
            result=cook();p=s.cooking.preview_undo(result['event']['id'])
            return s.cooking.confirm(Confirm(preview_id=p['preview_id'],request_id=new_id(),action='undo',confirmed=True))
        actions={'preferences_read':s.preferences.read,'preferences_save':save_profile,'inventory_read':s.inventory.read,'inventory_edit':edit,'recipe_search':s.recipes.search,'shopping':lambda:s.planning.shopping(s.planning.get(saved.id)),'plan_save':save_plan,'cooking_preview':lambda:s.cooking.preview(CookingSelection(recipe_id=r.id,recipe_revision=1,servings=1)),'cooking_confirm_with_preview':cook,'undo_with_setup_cooking':undo}
        output={}
        for name,action in actions.items():
            action();samples=[]
            for _ in range(20):
                t=time.perf_counter();action();samples.append(time.perf_counter()-t)
            output[name]={'seconds':samples,'median':statistics.median(samples),'p95':sorted(samples)[18],'max':max(samples),'target_met':max(samples)<=2}
        return {'environment':{'python':platform.python_version(),'platform':platform.platform()},'initial_workload':{'eligible_recipes':len(records),'inventory_lines':100,'saved_plans':1,'cooking_events':100},'cold_fixture_setup_seconds':cold,'note':'Mutation actions grow history after the initial workload. Some timings intentionally include preview/setup as named. No hosted model/network included.','actions':output,'passed':all(x['target_met'] for x in output.values())}
if __name__=='__main__':print(json.dumps(run(),indent=2))
