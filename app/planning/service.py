from datetime import date
from app.contracts.planning import Plan
from app.contracts.errors import require
from app.policies.plan_validation import validate
from app.policies.shopping import shopping

class PlanningService:
    def __init__(self,gateway,preferences,recipes,inventory):
        self.gateway,self.preferences,self.recipes,self.inventory=gateway,preferences,recipes,inventory
    def records(self,plan):
        result={}
        for slot in plan.slots:
            for dish in slot.dishes:
                try:result[(dish.recipe_id,dish.recipe_revision)]=self.recipes.get(dish.recipe_id,dish.recipe_revision)
                except Exception as e:
                    if not hasattr(e,'code'):raise
        return result
    def validate(self,plan):
        return validate(plan,self.preferences.read(),self.records(plan))
    def shopping(self,plan):
        stock=self.inventory.read()
        return {'plan_id':plan.id,'plan_revision':plan.revision,'stock_version':stock.version,
                'lines':shopping(plan,stock,self.records(plan))}
    def save(self,plan,expected):
        date.fromisoformat(plan.start_date)
        require(plan.revision==expected+1,'RevisionConflict','A saved revision must follow the expected revision exactly.')
        return self.gateway.save_plan(plan.model_copy(deep=True),expected)
    def get(self,id):return self.gateway.plan(id)
    def list(self):return self.gateway.plans()
    def preview_change(self,plan):
        return {'draft':plan.model_dump(mode='json'),'findings':[x.model_dump() for x in self.validate(plan)]}
