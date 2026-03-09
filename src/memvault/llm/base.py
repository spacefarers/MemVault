from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass
class SummaryResult:
    title: str
    summary: str


class LLMClient(Protocol):
    def summarize_document(self, text: str) -> SummaryResult: ...

