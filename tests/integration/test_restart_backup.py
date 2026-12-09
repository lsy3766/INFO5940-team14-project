import shutil
from app.persistence.database import Database
from app.persistence.gateway import Gateway
from app.contracts.recipes import IngredientLine

def test_stopped_database_snapshot_restores_all_state(services,tmp_path):
    g,r,i,c=services
    before=i.read();backup=tmp_path/'snapshot.sqlite3'
    # All operation-scoped connections are closed here; no app processes use fixture.
    shutil.copy2(g.db.path,backup)
    i.edit(IngredientLine(ingredient='raw rice',amount=25,unit='g'),before.version)
    assert i.read()!=before
    shutil.copy2(backup,g.db.path)
    reopened=Database(g.db.path);reopened.initialize()
    restored=Gateway(reopened)
    assert restored.stock()==before and len(restored.recipes())==1 and restored.events()==[]
