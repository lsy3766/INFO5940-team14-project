from app.contracts.planning import Finding
from .eligibility import allowed

def validate(plan, profile, recipes):
    findings = []
    def add(code,key,message,hard=True):
        findings.append(Finding(code=code,key=key,message=message,hard=hard))
    expected={(d,m) for d in range(5) for m in ("breakfast","lunch","dinner")}
    if {(s.day,s.meal) for s in plan.slots} != expected:
        add("InvalidPlan","structure","Require fifteen unique five-day meal slots.")
    ids=[d.id for s in plan.slots for d in s.dishes]
    if len(ids)!=len(set(ids)):add("InvalidPlan","dish_ids","Dish instance IDs must be unique.")
    families={d:set() for d in range(5)}
    for slot in plan.slots:
        if not slot.dishes and not slot.skipped:
            add('InvalidPlan',f'empty:{slot.day}:{slot.meal}',f'Day {slot.day+1} {slot.meal}: choose a dish or explicitly skip this meal.')
        if slot.skipped and any(d.state=='outstanding' for d in slot.dishes):
            add('InvalidPlan',f'skip:{slot.day}:{slot.meal}','Skipped meals cannot contain outstanding dishes.')
        duration=0
        for dish in slot.dishes:
            if dish.state != "outstanding":continue
            recipe=recipes.get((dish.recipe_id,dish.recipe_revision))
            if recipe is None or not allowed(recipe,profile.exclusions):
                add("IneligibleRecipe",dish.id,"Recipe is missing, ineligible or excluded.");continue
            if slot.meal not in recipe.meals:add("InvalidPlan",dish.id,f"Day {slot.day+1} {slot.meal}: {recipe.title} is not tagged for this meal.")
            duration+=recipe.minutes
            if recipe.role=="main":families[slot.day].add(recipe.family)
        budget=slot.minutes or getattr(profile,slot.meal+"_minutes")
        if duration>budget:
            key=f"{plan.draft_id}:{plan.revision}:time:{slot.day}:{slot.meal}:{duration}:{budget}"
            if key not in plan.permissions:add("SoftConstraintViolation",key,f"Day {slot.day+1} {slot.meal}: total {duration} minutes exceeds {budget}-minute budget.",False)
    for day in range(1,5):
        for family in sorted(families[day-1]&families[day]):
            key=f"{plan.draft_id}:{plan.revision}:repeat:{day-1}:{day}:{family}"
            if key not in plan.permissions:add("SoftConstraintViolation",key,f"Main family {family} repeats across days {day} and {day+1}.",False)
    return findings
