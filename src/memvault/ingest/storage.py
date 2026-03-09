from __future__ import annotations

import shutil
from pathlib import Path

from ..config import get_settings


def normalize_to_managed(src: Path) -> Path:
    """
    Copy a source file into the managed data directory.

    Returns the new managed path.
    """
    settings = get_settings()
    managed_dir = settings.data_dir / "managed"
    managed_dir.mkdir(parents=True, exist_ok=True)

    dest = managed_dir / src.name
    # If a file with the same name exists, keep the existing one.
    if not dest.exists():
        shutil.copy2(src, dest)
    return dest

