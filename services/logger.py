import logging
from pathlib import Path

LOGS_DIR = Path(__file__).resolve().parent.parent / 'logs'
LOGS_DIR.mkdir(exist_ok=True)

def setup_logger(name, log_file, level=logging.INFO):
    handler = logging.FileHandler(LOGS_DIR / log_file)
    formatter = logging.Formatter('%(asctime)s [%(levelname)s] %(name)s: %(message)s')
    handler.setFormatter(formatter)

    logger = logging.getLogger(name)
    logger.setLevel(level)
    if not logger.handlers:
        logger.addHandler(handler)

    return logger

aurora_logger = setup_logger('aurora', 'aurora.log')
security_logger = setup_logger('security', 'security.log')
error_logger = setup_logger('error', 'error.log', level=logging.ERROR)
api_logger = setup_logger('api', 'api.log')
