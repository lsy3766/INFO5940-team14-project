import os
from pathlib import Path
from dataclasses import dataclass,field

MODEL="gemini-3.5-flash-lite"

def read_key():
    key=os.environ.get("GEMINI_API_KEY","")
    if not key:
        path=Path(".env")
        if path.exists():
            for line in path.read_text().splitlines():
                name,sep,value=line.partition("=")
                if sep and name.strip()=="GEMINI_API_KEY":key=value.strip().strip("\"'");break
    return key

@dataclass
class Config:
    db_path: str=field(default_factory=lambda:os.environ.get("COOKING_DB",".local/cooking-assistant.sqlite3"))
    api_key: str=field(default_factory=read_key,repr=False)
    # Only the explicitly reviewed source domain is currently supported for URL review.
    source_hosts: tuple[str,...]=("pl.wikibooks.org",)
