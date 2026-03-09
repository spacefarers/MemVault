from memvault.parsers.chunking import chunk_text


def test_chunk_text_respects_max_chars() -> None:
    text = "a" * 5000
    chunks = chunk_text(text, max_chars=1000)
    assert len(chunks) >= 5
    assert all(len(c) <= 1000 for c in chunks)

