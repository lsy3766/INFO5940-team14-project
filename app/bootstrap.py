from dataclasses import dataclass
from app.config import Config
from app.persistence.migrations import initialize
from app.persistence.gateway import Gateway
from app.preferences.service import PreferencesService
from app.inventory.service import InventoryService
from app.recipes.service import RecipeService
from app.planning.service import PlanningService
from app.cooking.service import CookingService
from app.adapters.public_fetch import PublicFetcher
from app.adapters.provider import GeminiProvider
from app.orchestration.planner import Planner

@dataclass
class Services:
    preferences: PreferencesService
    inventory: InventoryService
    recipes: RecipeService
    planning: PlanningService
    cooking: CookingService
    planner: Planner

def build(config=None,provider=None):
    config=config or Config()
    db=initialize(config.db_path);gateway=Gateway(db)
    prefs=PreferencesService(gateway);inventory=InventoryService(gateway)
    recipes=RecipeService(gateway,PublicFetcher(config.source_hosts))
    planning=PlanningService(gateway,prefs,recipes,inventory)
    cooking=CookingService(gateway,recipes,inventory)
    planner=Planner(provider or GeminiProvider(config.api_key),prefs,inventory,recipes,planning)
    return Services(prefs,inventory,recipes,planning,cooking,planner)
