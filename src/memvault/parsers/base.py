from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List, Protocol


@dataclass
class ParsedDocument:
    pages: List[str]


class DocumentParser(Protocol):
    def can_handle(self, path: Path) -> bool: ...

    def parse(self, path: Path) -> ParsedDocument: ...

