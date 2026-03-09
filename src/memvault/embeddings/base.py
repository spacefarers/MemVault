from __future__ import annotations

from typing import List, Protocol


class EmbeddingClient(Protocol):
    def embed_text(self, texts: List[str]) -> List[List[float]]: ...

