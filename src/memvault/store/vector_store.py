from __future__ import annotations

from typing import List


def store_embeddings(artifact_id: int, chunk_ids: List[int], vectors: List[List[float]]) -> List[str]:
    """
    Placeholder that returns opaque vector references for stored embeddings.

    A future implementation can persist to Qdrant, LanceDB, FAISS, etc.
    """
    # For now, just fabricate in-memory-like refs.
    return [f"artifact:{artifact_id}:chunk:{cid}:idx:{i}" for i, cid in enumerate(chunk_ids)]

