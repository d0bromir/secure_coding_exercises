
import logging
import os
import tempfile
from pathlib import Path
from logging.handlers import RotatingFileHandler


def _log_path(filename):
    base = Path(tempfile.gettempdir())
    base.mkdir(parents=True, exist_ok=True)

    return str(base / filename)

LOG_PATH = _log_path("fixed8.log")

logger = logging.getLogger("fixed8")
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:
    handler = RotatingFileHandler(
        LOG_PATH,
        maxBytes=1_048_576,
        backupCount=3,
        encoding="utf-8"
    )
    handler.setLevel(logging.INFO)
    logger.addHandler(handler)

if os.name == "posix":
    os.chmod(LOG_PATH, 0o600)

def process_login(username, password):
    logger.info(
        "login attempt: username=%s password=***",
        username
    )
 def authenticate(username, password):
    return username == "alice" and password == "alicepass"
