from __future__ import annotations

import logging
from logging import Logger


def setup_logging(level: int = logging.INFO) -> None:
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    )


def get_logger(name: str) -> Logger:
    return logging.getLogger(name)

