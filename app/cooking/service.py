from app.contracts.errors import require
from app.policies.eligibility import allowed
from app.policies.quantities import scaled,reviewed,canonical,totals
from app.policies.cooking_guards import sufficient

class CookingService:
    def __init__(self,gateway,recipes,inventory):self.gateway,self.recipes,self.inventory=gateway,recipes,inventory
    def preview(self,selection):
        recipe=self.recipes.get(selection.recipe_id,selection.recipe_revision)
        current=self.recipes.get(selection.recipe_id)
        require(current.revision==recipe.revision,'StalePreview','Select the current reviewed recipe revision.')
        profile=self.gateway.profile();require(allowed(recipe,profile.exclusions),'IneligibleRecipe','Recipe is ineligible or excluded.')
        actual,notices=reviewed(scaled(recipe,selection.servings))
        if selection.actual is not None:
            actual=[canonical(x,actual=True) for x in selection.actual]
            names=set(totals(recipe.ingredients));given=set(totals(actual))
            require(given==names,'VariantApprovalRequired','Actual use must keep the recipe ingredient identities/dimensions; substitutions need an approved variant.')
            notices=[]
        stock=self.inventory.read();links=[]
        for link in selection.links:
            plan=self.gateway.plan(link.plan_id)
            d=next((d for s in plan.slots for d in s.dishes if d.id==link.dish_id),None)
            require(d is not None and d.revision==link.dish_revision and d.state=='outstanding','LinkedDishConflict','Linked dish changed.')
            require((d.recipe_id,d.recipe_revision)==(recipe.id,recipe.revision),'LinkedDishConflict','Links must use the selected recipe revision.')
            links.append(dict(plan_id=plan.id,dish_id=d.id,before=d.model_dump(mode='json')))
        require(len({(l['plan_id'],l['dish_id']) for l in links})==len(links),'LinkedDishConflict','Duplicate linked instances.')
        if links:require(sum(l['before']['servings'] for l in links)==selection.servings,'LinkedDishConflict','Linked servings must match cooked servings.')
        findings=[]
        try:sufficient(actual,stock)
        except Exception as e:
            if not hasattr(e,'code'):raise
            findings.append({'code':e.code,'message':e.message})
        balances=totals(stock.lines)
        prospective=[{'ingredient':name,'unit':unit,'before':str(balances.get((name,unit),0)),
                      'actual_use':str(value),'after_if_sufficient':str(balances.get((name,unit),0)-value) if balances.get((name,unit),0)>=value else None,
                      'shortage':str(max(0,value-balances.get((name,unit),0)))} for (name,unit),value in totals(actual).items()]
        body={'balance_preview':prospective,'recipe':recipe.model_dump(mode='json'),'actual':[x.model_dump(mode='json') for x in actual],
              'servings':selection.servings,'stock_version':stock.version,'exclusions':sorted(profile.exclusions),
              'links':links,'notices':notices,'findings':findings}
        return self.gateway.preview('cook',body)
    def confirm(self,command):return self.gateway.confirm(command)
    def preview_undo(self,event_id):
        event=next((e for e in self.gateway.events() if e['id']==event_id),None)
        require(event is not None and event['kind']=='cook','NotFound','Original cooking event not found.')
        # Confirmation repeats all guards atomically; this preview is not write authority.
        stock=self.inventory.read();findings=[]
        if stock.version!=event['post_version']:findings.append('Inventory changed after this cooking; use a separately confirmed manual correction.')
        if any(e.get('original')==event_id for e in self.gateway.events()):findings.append('This event has already been compensated.')
        for link in event.get('links',[]):
            plan=self.gateway.plan(link['plan_id'])
            dish=next((d for s in plan.slots for d in s.dishes if d.id==link['dish_id']),None)
            if dish is None or dish.model_dump(mode='json')!=link['after']:findings.append('A linked planned dish changed; the whole undo is blocked.')
        return self.gateway.preview('undo',{'event_id':event_id,'stock_version':stock.version,'event':event,'findings':findings})
    def history(self):return self.gateway.events()
    def outcome(self,id):return self.gateway.outcome(id)
