import logging
import tempfile
from pathlib import Path

def _log_path(filename):
    base = Path(tempfile.gettempdir())
    base.mkdir(parents=True, exist_ok=True)
    return str(base / filename)

logger = logging.getLogger('fixed8')
logger.setLevel(logging.INFO)
logger.propagate = False

log_file = str(Path(_log_path('fixed8.log')).resolve())

if not any(
    isinstance(h, logging.FileHandler)
    and h.baseFilename == log_file
    for h in logger.handlers
):
    handler = logging.FileHandler(
        log_file,
        mode='w',
        encoding='utf-8'
    )
    handler.setFormatter(
        logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    )
    logger.addHandler(handler)

def process_login(username, password):
    logger.info(
        'login attempt: username=%s password=***',
        username
    )
    return username == 'alice' and password == 'alicepass'
