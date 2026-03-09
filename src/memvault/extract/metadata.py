from __future__ import annotations

from dataclasses import dataclass
from typing import List, Dict, Any


@dataclass
class MetadataResult:
    title: str
    summary: str
    keywords: List[str]
    entities: List[str]
    extra: Dict[str, Any]


def basic_metadata_from_text(text: str) -> MetadataResult:
    """
    Very naive metadata extraction as a placeholder.

    This can be replaced by an LLM-powered extractor later.
    """
    first_line = text.strip().splitlines()[0] if text.strip() else ""
    title = first_line[:120]
    summary = text[:500]
    return MetadataResult(
        title=title,
        summary=summary,
        keywords=[],
        entities=[],
        extra={},
    )

