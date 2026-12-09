import sqlite3
from pathlib import Path
from contextlib import contextmanager
from app.contracts.errors import DomainError, require

class Database:
    def __init__(self,path):
        self.path=Path(path)
    def initialize(self):
        self.path.parent.mkdir(parents=True,exist_ok=True)
        fresh=not self.path.exists()
        with self.connect() as c:
            if fresh:
                c.executescript(Path(__file__).with_name("schema.sql").read_text())
            else:
                try:
                    require(c.execute("SELECT value FROM meta WHERE key='schema'").fetchone()[0]==1,"InvalidDatabase","Unsupported database schema; do not reset existing data.")
                    require(c.execute("PRAGMA quick_check").fetchone()[0]=="ok","InvalidDatabase","Database integrity check failed.")
                except (sqlite3.Error,TypeError,IndexError):
                    raise DomainError("InvalidDatabase","Existing database is incompatible; restore a verified backup.") from None
    @contextmanager
    def connect(self,write=False):
        c=sqlite3.connect(self.path,timeout=0,isolation_level=None)
        c.row_factory=sqlite3.Row
        try:
            c.execute("PRAGMA foreign_keys=ON")
            c.execute("PRAGMA synchronous=FULL")
            if write:c.execute("BEGIN IMMEDIATE")
            else:c.execute("BEGIN")
            yield c
            if c.in_transaction:c.execute("COMMIT")
        except sqlite3.OperationalError as e:
            if c.in_transaction:c.execute("ROLLBACK")
            raise DomainError("DatabaseBusy" if "lock" in str(e).lower() else "DatabaseError","Database operation could not complete; reload or retry the original action.") from None
        except BaseException:
            if c.in_transaction:c.execute("ROLLBACK")
            raise
        finally:c.close()
