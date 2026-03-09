from __future__ import annotations

from typing import Iterable, List


def chunk_text(text: str, max_chars: int = 2000) -> List[str]:
    """
    Naive character-based chunking with paragraph awareness.
    """
    if not text:
        return []

    paragraphs: List[str] = [p for p in text.split("\n\n") if p.strip()]
    chunks: List[str] = []
    current: List[str] = []
    current_len = 0

    def flush() -> None:
        nonlocal current, current_len
        if current:
            chunks.append("\n\n".join(current))
            current = []
            current_len = 0

    for para in paragraphs:
        if current_len + len(para) + 2 <= max_chars:
            current.append(para)
            current_len += len(para) + 2
        else:
            flush()
            if len(para) <= max_chars:
                current.append(para)
                current_len = len(para)
            else:
                # Hard split very long paragraphs
                for i in range(0, len(para), max_chars):
                    chunks.append(para[i : i + max_chars])

    flush()
    return chunks


def chunk_pages(pages: Iterable[str], max_chars: int = 2000) -> List[str]:
    combined = "\n\n".join(pages)
    return chunk_text(combined, max_chars=max_chars)

