import logging, tempfile
from pathlib import Path

def _log_path(filename):
    base = Path(tempfile.gettempdir()); base.mkdir(parents=True, exist_ok=True)
    return str(base / filename)

logger = logging.getLogger('vuln8')
if not logger.handlers:  # само един handler, без дублиране
    logger.addHandler(logging.FileHandler(_log_path('vuln8.log'), encoding='utf-8'))
    logger.setLevel(logging.INFO)

def _clean(value):
    # премахва нови редове, за да не може да се подправят редове в лога
    return str(value).replace('\r', '').replace('\n', '')

def process_login(username, password):
    # паролата никога не се записва, само маска
    logger.info('login attempt: username=%s password=***', _clean(username))
    return username == 'alice' and password == 'alicepass'
