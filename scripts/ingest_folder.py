from __future__ import annotations

import argparse
from pathlib import Path

from memvault.config import ensure_data_subdirs
from memvault.db import SessionLocal, init_db
from memvault.ingest.pipeline import ingest_folder
from memvault.logging import setup_logging, get_logger


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest a folder of documents into MemVault.")
    parser.add_argument(
        "folder",
        type=str,
        nargs="?",
        default="data/inbox",
        help="Folder to scan (default: data/inbox)",
    )
    args = parser.parse_args()

    setup_logging()
    logger = get_logger("memvault.scripts.ingest_folder")

    ensure_data_subdirs()
    init_db()

    folder = Path(args.folder).resolve()
    if not folder.exists():
        logger.error("Folder does not exist: %s", folder)
        raise SystemExit(1)

    with SessionLocal() as session:
        ingest_folder(session, folder)


if __name__ == "__main__":
    main()

