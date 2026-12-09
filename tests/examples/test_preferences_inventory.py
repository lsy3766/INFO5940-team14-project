import pytest
from app.contracts.errors import DomainError
from app.contracts.recipes import IngredientLine
from app.contracts.inventory import Preferences

def test_profile_roundtrip_and_stock_conflict(services):
    g,r,i,c=services;p=g.save_profile(Preferences(diners=10,exclusions=['egg']))
    assert p.revision==1 and g.profile()==p
    with pytest.raises(DomainError):g.save_profile(Preferences(diners=1))
    snapshot=i.read()
    i.edit(IngredientLine(ingredient='egg',amount=2,unit='count'),snapshot.version)
    with pytest.raises(DomainError):i.edit(IngredientLine(ingredient='egg',amount=3,unit='count'),snapshot.version)
    assert i.read().version==snapshot.version+1

def test_manual_add_correct_remove_without_cooking(services):
    g,r,i,c=services
    line=IngredientLine(ingredient='rice',amount=500,unit='g')
    i.edit(line,i.read().version)
    i.edit(line.model_copy(update={'amount':250}),i.read().version,add=True)
    assert next(q.amount for q in i.read().lines if q.ingredient=='rice')==750
    i.edit(line.model_copy(update={'amount':600}),i.read().version)
    assert next(q.amount for q in i.read().lines if q.ingredient=='rice')==600
    i.edit(line,i.read().version,remove=True)
    assert not any(q.ingredient=='rice' for q in i.read().lines) and c.history()==[]
