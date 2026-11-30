"""
logger.py

Central logging module for the Gene Correlation Pipeline.

Features
--------
✓ Console logging
✓ File logging
✓ Dataset-specific loggers
✓ Master logger
✓ Worker logger
✓ Automatic log directory creation
✓ Thread-safe (Python logging module)
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Optional

from config import (
    LOG_ROOT,
    LOG_LEVEL,
    ENABLE_CONSOLE_LOG,
    ENABLE_FILE_LOG,
)

###############################################################################
# LOG FORMAT
###############################################################################

LOG_FORMAT = (
    "%(asctime)s | "
    "%(levelname)-8s | "
    "%(name)-20s | "
    "%(message)s"
)

DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

###############################################################################
# INTERNAL CACHE
###############################################################################

_LOGGERS = {}

###############################################################################
# LEVEL
###############################################################################

LEVEL = getattr(logging, LOG_LEVEL.upper(), logging.INFO)

###############################################################################
# HELPERS
###############################################################################


def _formatter() -> logging.Formatter:
    return logging.Formatter(
        fmt=LOG_FORMAT,
        datefmt=DATE_FORMAT
    )


def _console_handler():

    handler = logging.StreamHandler()

    handler.setLevel(LEVEL)

    handler.setFormatter(_formatter())

    return handler


def _file_handler(path: Path):

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    handler = logging.FileHandler(path)

    handler.setLevel(LEVEL)

    handler.setFormatter(_formatter())

    return handler


###############################################################################
# LOGGER CREATION
###############################################################################

def get_logger(
    name: str,
    logfile: Optional[Path] = None
):

    if name in _LOGGERS:
        return _LOGGERS[name]

    logger = logging.getLogger(name)

    logger.setLevel(LEVEL)

    logger.propagate = False

    if ENABLE_CONSOLE_LOG:

        logger.addHandler(
            _console_handler()
        )

    if ENABLE_FILE_LOG and logfile is not None:

        logger.addHandler(
            _file_handler(logfile)
        )

    _LOGGERS[name] = logger

    return logger


###############################################################################
# MASTER LOGGER
###############################################################################

def get_master_logger():

    return get_logger(
        "MASTER",
        LOG_ROOT / "master.log"
    )


###############################################################################
# DATASET LOGGER
###############################################################################

def get_dataset_logger(dataset: str):

    return get_logger(
        dataset,
        LOG_ROOT / f"{dataset}.log"
    )


###############################################################################
# WORKER LOGGER
###############################################################################

def get_worker_logger(worker_id: int):

    return get_logger(
        f"Worker-{worker_id}",
        LOG_ROOT / f"worker_{worker_id}.log"
    )


###############################################################################
# EXCEPTION LOGGER
###############################################################################

def log_exception(
    logger,
    exception: Exception
):

    logger.exception(str(exception))


###############################################################################
# STARTUP
###############################################################################

MASTER_LOGGER = get_master_logger()
