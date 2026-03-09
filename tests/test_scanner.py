from pathlib import Path

from memvault.ingest.scanner import scan_folder


def test_scan_folder_finds_supported_files(tmp_path: Path) -> None:
    (tmp_path / "a.txt").write_text("hello")
    (tmp_path / "b.pdf").write_bytes(b"%PDF-1.4")
    (tmp_path / "ignored.bin").write_bytes(b"\x00\x01")

    found = {p.name for p in scan_folder(tmp_path)}
    assert "a.txt" in found
    assert "b.pdf" in found
    assert "ignored.bin" not in found

