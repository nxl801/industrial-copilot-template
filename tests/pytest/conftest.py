import os
from pathlib import Path
import logging


def ensure_dir(path_value: str) -> Path:
    path = Path(path_value)
    path.mkdir(parents=True, exist_ok=True)
    return path


ARTIFACT_DIR = ensure_dir(os.getenv('ARTIFACT_DIR', 'artifacts'))
LOG_DIR = ensure_dir(os.getenv('LOG_DIR', 'logs'))
REPORT_DIR = ensure_dir(os.getenv('REPORT_DIR', 'reports'))

logging.basicConfig(level=logging.INFO)
