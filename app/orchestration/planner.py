import asyncio,json
from google.genai import types
from app.contracts.errors import require,DomainError
from .budget import Budget
from .tools import Tools
from .traces import Trace

def day_candidate_guidance(available,preferences):
    """Optional read-only retrieval guidance; validator remains authoritative."""
    families=sorted({r['family'] for r in available if r['role']=='main'})
    groups={family:index%2 for index,family in enumerate(families)}
    pools={str(parity):{meal:[r['id'] for r in available if meal in r['meals'] and r['minutes']<=preferences[meal+'_minutes'] and (r['role']!='main' or groups[r['family']]==parity)] for meal in ['breakfast','lunch','dinner']} for parity in [0,1]}
    if not all(pools[str(p)][m] for p in [0,1] for m in ['breakfast','lunch','dinner']):return {}
    return {str(day):pools[str(day%2)] for day in range(5)}


class Planner:
    def __init__(self,provider,prefs,inventory,recipes,planning):
        self.provider,self.prefs,self.inventory,self.recipes,self.planning=provider,prefs,inventory,recipes,planning
    async def propose(self,prompt,start_date,existing=None):
        require(len(prompt)<=2000,'InvalidInput','Keep planning requests within 2000 characters.')
        budget=Budget();trace=Trace();tools=Tools(self.prefs,self.inventory,self.recipes,self.planning,trace,start_date,existing)
        context={n:tools.dispatch(n,{}) for n in ['read_preferences','read_inventory','retrieve_recipes']}
        if existing is not None:context['existing_plan']=existing.model_dump(mode='json')
        available=context['retrieve_recipes']
        context['within_budget_recipe_ids_by_meal']={meal:[r['id'] for r in available if meal in r['meals'] and r['minutes']<=context['read_preferences'][meal+'_minutes']] for meal in ['breakfast','lunch','dinner']}
        context['recommended_recipe_ids_by_day_and_meal']=day_candidate_guidance(available,context['read_preferences'])
        missing=[meal for meal in ['breakfast','lunch','dinner'] if not any(meal in r['meals'] for r in available)]
        if missing:
            return {'status':'infeasible','explanation':'No exclusion-safe eligible recipe for: '+', '.join(missing)+'. Review sources or explicitly change meal constraints.','draft':None,'findings':[], 'trace':trace.result()}
        contents=[types.Content(role='user',parts=[types.Part(text='Request: '+prompt+'; start date '+start_date+'; grounded context '+json.dumps(context))])]
        try:
            async with asyncio.timeout(budget.remaining()):
                for _ in range(3):
                    content=await self.provider.turn(contents,tools.schemas(),budget.next_call())
                    require(content is not None and content.parts,'ModelUnavailable','Model returned no usable parts.')
                    contents.append(content);responses=[]
                    calls=[p.function_call for p in content.parts if p.function_call]
                    require(len(calls)<=10,'ToolRejected','Excessive tool batch rejected.')
                    validated_this_turn=False
                    for call in calls:
                        budget.remaining()
                        if call.name=='validate_plan' and (validated_this_turn or tools.validations>=2):
                            result={'error':'ToolRejected','message':'Only one complete proposal per turn and one requested revision are allowed.'}
                            trace.add(call.name,{},result)
                        else:
                            if call.name=='validate_plan':
                                if tools.validations>0:budget.revise()
                                validated_this_turn=True
                            result=tools.dispatch(call.name,dict(call.args or {}))
                        responses.append(types.Part.from_function_response(name=call.name,response={'result':result}))
                    if tools.candidate is not None and not tools.findings:
                        return {'status':'valid_proposal','draft':tools.candidate.model_dump(mode='json'),'findings':[],'trace':trace.result(),'explanation':'Validated proposal only; explicit Save is required.'}
                    if not calls:break
                    if tools.validations>=2:break
                    contents.append(types.Content(role='user',parts=responses))
        except TimeoutError:raise DomainError('Timeout','Overall planning deadline exhausted; no domain changes.',trace.result()) from None
        except DomainError as error:
            error.trace=trace.result()+[{'tool':'provider_or_budget_failure','arguments':{},'result':{'error':error.code}}]
            raise
        if tools.candidate is not None:
            strict_missing=[meal for meal in ['breakfast','lunch','dinner'] if not any(meal in r['meals'] and r['minutes']<=context['read_preferences'][meal+'_minutes'] for r in available)]
            explanation=('No eligible recipe fits the current time budget for '+', '.join(strict_missing)+'. This draft requires explicit exception review, never an automatic relaxation.') if strict_missing else 'Proposal has unresolved findings; no success or save claimed.'
            return {'status':'needs_review','draft':tools.candidate.model_dump(mode='json'),'findings':[f.model_dump() for f in tools.findings],'trace':trace.result(),'explanation':explanation}
        raise DomainError('ModelUnavailable','No tool-validated plan produced within the bounded attempt; explicitly retry.',trace.result())
