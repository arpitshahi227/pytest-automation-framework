import logging
from pathlib import Path

LOG_PATH = Path("logs")
LOG_PATH.mkdir(exist_ok=True)


def get_logger(name=__name__):
    logger = logging.getLogger(name)
    if not logger.handlers:
        fh = logging.FileHandler(LOG_PATH / "framework.log")
        fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s")
        fh.setFormatter(fmt)
        logger.addHandler(fh)
        logger.setLevel(logging.INFO)
    return logger