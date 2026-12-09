import os
import pytest
from hypothesis import settings
from app.contracts.recipes import Recipe,IngredientLine,Provenance
from app.persistence.database import Database
from app.persistence.gateway import Gateway
from app.recipes.service import RecipeService
from app.inventory.service import InventoryService
from app.cooking.service import CookingService
settings.register_profile('ci',max_examples=50,deadline=None,print_blob=True)
settings.load_profile(os.environ.get('HYPOTHESIS_PROFILE','ci'))

@pytest.fixture
def recipe():
    return Recipe(id='rice',revision=1,title='Fictional rice test fixture',base_servings=1,
        ingredients=[IngredientLine(ingredient='raw rice',amount='100',unit='g')],instructions=['Test fixture only.'],
        meals=['breakfast','lunch','dinner'],cuisine='Chinese',minutes=10,role='main',family='rice',
        provenance=Provenance(source='fixture://fictional-not-corpus',retrieved='2026-12-08',reviewed=True,permission_evidence='Team-authored test fixture; not counted toward corpus'))

@pytest.fixture
def services(tmp_path,recipe):
    db=Database(tmp_path/'state.sqlite3');db.initialize();g=Gateway(db)
    r=RecipeService(g);r.save(recipe,0);i=InventoryService(g)
    i.edit(IngredientLine(ingredient='raw rice',amount='1000',unit='g'),0)
    return g,r,i,CookingService(g,r,i)
