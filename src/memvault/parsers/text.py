from __future__ import annotations

from pathlib import Path
from typing import List

from .base import DocumentParser, ParsedDocument


TEXT_EXTENSIONS = {".txt", ".md"}


class TextParser(DocumentParser):
    def can_handle(self, path: Path) -> bool:
        return path.suffix.lower() in TEXT_EXTENSIONS

    def parse(self, path: Path) -> ParsedDocument:
        text = path.read_text(encoding="utf-8", errors="ignore")
        # Treat whole file as a single page for now.
        pages: List[str] = [text]
        return ParsedDocument(pages=pages)

