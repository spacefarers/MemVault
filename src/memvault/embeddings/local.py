from __future__ import annotations

from typing import List

import httpx

from ..config import get_settings
from .base import EmbeddingClient


class OpenAICompatibleEmbeddingClient(EmbeddingClient):
    def __init__(self) -> None:
        settings = get_settings()
        self._base = settings.embedding_api_base.rstrip("/")
        self._key = settings.embedding_api_key
        self._model = settings.embedding_model

    def embed_text(self, texts: List[str]) -> List[List[float]]:
        if not texts:
            return []

        url = f"{self._base}/embeddings"
        headers = {"Authorization": f"Bearer {self._key}"}
        payload = {"model": self._model, "input": texts}

        with httpx.Client(timeout=60) as client:
            resp = client.post(url, headers=headers, json=payload)
            resp.raise_for_status()
            data = resp.json()

        vectors: List[List[float]] = [d["embedding"] for d in data["data"]]
        return vectors

