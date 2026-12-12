import json
import tempfile
from pathlib import Path

DATAFILE = Path(tempfile.gettempdir()) / "fixed_json.dat"

def save(obj):
    DATAFILE.parent.mkdir(parents=True, exist_ok=True)
    with open(DATAFILE, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(obj))

def load_and_use():
    with open(DATAFILE, "r", encoding="utf-8") as fh:
        obj = json.loads(fh.read())
    return obj