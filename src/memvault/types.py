from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional


@dataclass
class IngestedChunk:
    artifact_id: int
    index: int
    content: str
    page_num: Optional[int] = None


@dataclass
class IngestResult:
    artifact_path: Path
    artifact_id: int
    chunk_ids: List[int]

