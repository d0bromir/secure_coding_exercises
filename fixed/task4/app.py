import json
import tempfile
from pathlib import Path

# per-user temp path (portable)
DATAFILE = Path(tempfile.gettempdir()) / "fixed_json.dat"

def save(obj):
    DATAFILE.parent.mkdir(parents=True, exist_ok=True)
    # JSON е само данни: при зареждане не се изпълнява код
    with open(DATAFILE, "w", encoding="utf-8") as fh:
        json.dump(obj, fh)

def load_and_use():
    with open(DATAFILE, "r", encoding="utf-8") as fh:
        return json.load(fh)
