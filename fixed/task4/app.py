import json
import tempfile
from pathlib import Path

DATAFILE = Path(tempfile.gettempdir()) / "vuln_pickle.dat"


def save(obj):
    DATAFILE.parent.mkdir(parents=True, exist_ok=True)
    data = json.dumps(obj, ensure_ascii=False)
    DATAFILE.write_text(data, encoding="utf-8")


def load_and_use():
    with DATAFILE.open("r", encoding="utf-8") as file:
        return json.load(file)
