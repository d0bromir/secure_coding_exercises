
import logging
import tempfile
from pathlib import Path
from logging.handlers import RotatingFileHandler

def _log_path(filename):
    base = Path(tempfile.gettempdir())
    base.mkdir(parents=True, exist_ok=True)
    return base / filename

logger = logging.getLogger('vuln8')
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:
    handler = RotatingFileHandler(
        _log_path('vuln8.log'),
        maxBytes=1024 * 1024,
        backupCount=3,
        encoding='utf-8'
    )

    logger.addHandler(handler)

def _clean(value):
    return str(value).replace('\r', '').replace('\n', '')

def process_login(username, password):
    logger.info(
        'login attempt: username=%s password=***',
        _clean(username)
    )

    return username == 'alice' and password == 'alicepass'
