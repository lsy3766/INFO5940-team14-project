from datetime import date
from pydantic import BaseModel,ConfigDict,Field
from typing import Literal
from app.contracts.common import new_id
from app.contracts.planning import Plan,Slot,Dish
from app.contracts.errors import require,DomainError

class ToolArgs(BaseModel):
    model_config=ConfigDict(extra='forbid')
class SearchArgs(ToolArgs):
    query:str=Field(default='',max_length=200)
    meal:Literal['breakfast','lunch','dinner']|None=None
class ProposedDish(ToolArgs):
    recipe_id:str
    servings:int=Field(strict=True,ge=1,le=10)
class ProposedSlot(ToolArgs):
    day:int=Field(ge=0,le=4)
    meal:Literal['breakfast','lunch','dinner']
    dishes:list[ProposedDish]=Field(min_length=1,max_length=10)
class ValidateArgs(ToolArgs):
    slots:list[ProposedSlot]=Field(min_length=15,max_length=15)

class Tools:
    def __init__(self,prefs,inventory,recipes,planning,trace,start_date,existing=None):
        self.prefs,self.inventory,self.recipes,self.planning,self.trace=prefs,inventory,recipes,planning,trace
        self.existing=existing
        self.start_date=date.fromisoformat(start_date).isoformat();self.candidate=None;self.findings=[];self.validations=0
    @staticmethod
    def schemas():
        return [{'name':'read_preferences','description':'Read local preferences; no writes.','parameters_json_schema':{'type':'object','properties':{}}},
          {'name':'read_inventory','description':'Read available inventory; no writes.','parameters_json_schema':{'type':'object','properties':{}}},
          {'name':'retrieve_recipes','description':'Retrieve eligible attributed recipes by query and optional meal.','parameters_json_schema':SearchArgs.model_json_schema()},
          {'name':'validate_plan','description':'Validate a complete proposed five-day plan. All dishes must reference supplied recipe IDs. No saving or permissions.','parameters_json_schema':ValidateArgs.model_json_schema()}]
    def dispatch(self,name,args):
        try:
            if name=='read_preferences':
                ToolArgs.model_validate(args);result=self.prefs.read().model_dump(mode='json')
            elif name=='read_inventory':
                ToolArgs.model_validate(args);result=self.inventory.read().model_dump(mode='json')
            elif name=='retrieve_recipes':
                a=SearchArgs.model_validate(args)
                result=[{'id':r.id,'revision':r.revision,'title':r.title,'meals':r.meals,'minutes':r.minutes,'family':r.family,'role':r.role,'ingredients':[x.ingredient for x in r.ingredients],'base_servings':r.base_servings,'source':r.provenance.source} for r in self.recipes.search(a.query,a.meal)]
            elif name=='validate_plan':
                a=ValidateArgs.model_validate(args);self.validations+=1
                require(self.validations<=2,'PlanningBudgetExceeded','Only an initial plan and one revised proposal are allowed.')
                slots=[]
                for slot in a.slots:
                    dishes=[]
                    previous=next((s for s in self.existing.slots if (s.day,s.meal)==(slot.day,slot.meal)),None) if self.existing else None
                    expected_servings=previous.dishes[0].servings if previous and previous.dishes else self.prefs.read().diners
                    for d in slot.dishes:
                        require(d.servings==expected_servings,'InvalidInput','Use the configured diners for shared dishes; user meal overrides remain explicit edits.')
                        r=self.recipes.get(d.recipe_id)
                        dishes.append(Dish(id=new_id(),recipe_id=r.id,recipe_revision=r.revision,servings=d.servings))
                    if self.existing is not None:
                        old=next(s for s in self.existing.slots if (s.day,s.meal)==(slot.day,slot.meal))
                        retained=[d.model_copy(deep=True) for d in old.dishes if d.state!='outstanding']
                        dishes=(retained+dishes) if any(d.state=='outstanding' for d in old.dishes) else retained
                    slots.append(Slot(day=slot.day,meal=slot.meal,dishes=dishes,skipped=bool(previous and previous.skipped and not dishes)))
                self.candidate=Plan(id=self.existing.id if self.existing else new_id(),revision=self.existing.revision+1 if self.existing else 1,start_date=self.existing.start_date if self.existing else self.start_date,slots=slots)
                self.findings=self.planning.validate(self.candidate)
                locations={d.id:{'day':s.day,'meal':s.meal,'recipe_id':d.recipe_id} for s in self.candidate.slots for d in s.dishes}
                result={'valid':not self.findings,'findings':[dict(f.model_dump(),location=locations.get(f.key)) for f in self.findings]}
            else:raise DomainError('ToolRejected','Only declared read/compute tools are available.')
        except DomainError as e:result={'error':e.code,'message':e.message}
        except (ValueError,TypeError):result={'error':'InvalidInput','message':'Tool arguments failed validation.'}
        summary={'count':len(result)} if isinstance(result,list) else result
        self.trace.add(name,args if name!='validate_plan' else {'slots':len(args.get('slots',[]))},summary)
        return result
