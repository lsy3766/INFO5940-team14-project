import subprocess,sys,json
from pathlib import Path
from app.persistence.database import Database
from app.persistence.gateway import Gateway

def test_interrupted_uncommitted_transaction_rolls_back(tmp_path):
    path=tmp_path/'crash.sqlite3';db=Database(path);db.initialize()
    script="import sqlite3,os,sys;c=sqlite3.connect(sys.argv[1],isolation_level=None);c.execute('BEGIN IMMEDIATE');c.execute(\"UPDATE meta SET value=99 WHERE key='stock'\");os._exit(0)"
    subprocess.run([sys.executable,'-c',script,str(path)],check=True)
    db.initialize();assert Gateway(db).stock().version==0
