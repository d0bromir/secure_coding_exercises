import json
import tempfile
from pathlib import Path

# per-user temp path (portable)
DATAFILE = Path(tempfile.gettempdir()) / "fixed_json.dat"

def save(obj):
    DATAFILE.parent.mkdir(parents=True, exist_ok=True)
    with open(DATAFILE, "w", encoding="utf-8") as fh:
        json.dump(obj, fh)

def load_and_use():
    with open(DATAFILE, "r", encoding="utf-8") as fh:
        obj = json.load(fh)
    return obj