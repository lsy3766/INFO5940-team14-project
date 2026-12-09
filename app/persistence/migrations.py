from .database import Database

def initialize(path):
    """Only create a missing schema; never silently migrate/reset unknown state."""
    db=Database(path)
    db.initialize()
    return db
