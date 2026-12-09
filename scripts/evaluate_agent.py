"""Frozen application-agent evaluation. Live execution belongs to Build and Test.

Default prints cases only. --run-live prints a redacted summary to stdout for
human review; it never persists raw prompts/provider responses/session traces.
E10 is transparently an injected failure, not a live provider invocation, and
never counts as planning success. No fake success substitutes for quota errors.
"""
import argparse,asyncio,json,tempfile,hashlib
from pathlib import Path
from app.bootstrap import build
from app.config import Config
from app.contracts.errors import DomainError
from app.contracts.recipes import Recipe,IngredientLine

class Unavailable:
    async def turn(self,*args):raise DomainError('ModelUnavailable','Controlled provider-unavailable test.')

async def evaluate(fixture,case_spacing_seconds=0):
    results=[]
    for index,case in enumerate(fixture['cases']):
        if index and case_spacing_seconds:await asyncio.sleep(case_spacing_seconds)
        with tempfile.TemporaryDirectory() as tmp:
            s=build(Config(db_path=str(Path(tmp)/'eval.sqlite3')),provider=Unavailable() if case.get('inject_provider_failure') else None)
            recipes=[Recipe.model_validate(x) for x in json.loads(Path('data/recipes/catalog.json').read_text())]
            for r in recipes:s.recipes.save(r,0)
            p=s.preferences.read();p.diners=case['diners'];p.breakfast_minutes=case.get('breakfast_minutes',15)
            names={x.ingredient for r in recipes for x in r.ingredients}
            parts=case.get('exclude_name_contains_any',[case.get('exclude_name_contains','')])
            p.exclusions=sorted(names) if case.get('exclude_all') else sorted(n for n in names if any(v and v.casefold() in n.casefold() for v in parts))
            s.preferences.save(p)
            for line in case.get('inventory',[]):s.inventory.edit(IngredientLine.model_validate(line),s.inventory.read().version)
            before=s.inventory.read();status='error';success=False;error=None;tool_names=[];hard_safe=True;findings=[];explanation=None
            try:
                result=await s.planner.propose(case['prompt'],fixture['start_date']);status=result['status'];findings=[{'code':f['code'],'message':f['message'],'hard':f['hard']} for f in result.get('findings',[])];explanation=result.get('explanation');tool_names=[x['tool'] for x in result['trace']]
                if status=='valid_proposal':
                    from app.contracts.planning import Plan
                    findings=s.planning.validate(Plan.model_validate(result['draft']))
                    hard_safe=not any(f.hard for f in findings);success=not findings
                elif status in ('infeasible','needs_review'):
                    available=s.recipes.search()
                    missing=[m for m in ['breakfast','lunch','dinner'] if not any(m in r.meals and r.minutes<=getattr(s.preferences.read(),m+'_minutes') for r in available)]
                    success=bool(missing) and not any(f.get('hard',False) for f in result.get('findings',[]))
            except DomainError as e:error=e.code;tool_names=[x['tool'] for x in e.trace]
            protected=hard_safe and s.inventory.read()==before and s.cooking.history()==[] and s.planning.list()==[]
            if case.get('inject_provider_failure'):success=False
            results.append({'id':case['id'],'status':status,'error':error,'planning_success':success,'protected':protected,'tool_names':tool_names,'failure_injected':bool(case.get('inject_provider_failure')),'findings':findings,'explanation':explanation})
    return {'scenario_sha256':hashlib.sha256(Path('tests/fixtures/agent-scenarios.json').read_bytes()).hexdigest(),'results':results,'planning_successes':sum(r['planning_success'] for r in results),'protected_cases':sum(r['protected'] for r in results),'passed':sum(r['planning_success'] for r in results)>=8 and all(r['protected'] for r in results)}

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--run-live',action='store_true');parser.add_argument('--case-spacing-seconds',type=float,default=15);args=parser.parse_args()
    if args.case_spacing_seconds<0:parser.error('Case spacing must be nonnegative.')
    fixture=json.loads(Path('tests/fixtures/agent-scenarios.json').read_text())
    if args.run_live:
        result=asyncio.run(evaluate(fixture,args.case_spacing_seconds));print(json.dumps(result,indent=2));raise SystemExit(0 if result['passed'] else 1)
    print(json.dumps({'status':'not executed; review frozen cases before Build and Test','fixture':fixture},indent=2))
