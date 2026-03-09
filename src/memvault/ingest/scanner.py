from __future__ import annotations

from pathlib import Path
from typing import Iterable, List, Set

SUPPORTED_EXTENSIONS: Set[str] = {
    ".pdf",
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".txt",
    ".md",
    ".docx",
}


def iter_files(root: Path) -> Iterable[Path]:
    """Yield all files under root recursively."""
    if not root.exists():
        return []
    for path in root.rglob("*"):
        if path.is_file():
            yield path


def is_supported(path: Path) -> bool:
    return path.suffix.lower() in SUPPORTED_EXTENSIONS


def scan_folder(root: Path) -> List[Path]:
    """Return supported files under a folder."""
    return [p for p in iter_files(root) if is_supported(p)]

