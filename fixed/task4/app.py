import json
import tempfile
from pathlib import Path

# Portable per-user temp path
DATAFILE = Path(tempfile.gettempdir()) / "vuln_pickle.dat"


def save(obj):
    DATAFILE.parent.mkdir(parents=True, exist_ok=True)

    with open(DATAFILE, "w", encoding="utf-8") as fh:
        json.dump(obj, fh)


def load_and_use():
    with open(DATAFILE, "r", encoding="utf-8") as fh:
        return json.load(fh)
