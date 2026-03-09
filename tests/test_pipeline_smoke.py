from pathlib import Path

from memvault.config import get_settings
from memvault.db import SessionLocal, init_db
from memvault.ingest.pipeline import ingest_folder


def test_ingest_folder_empty(tmp_path: Path, monkeypatch) -> None:
    # Point data dir at tmp_path so we don't touch real data/
    monkeypatch.setenv("MEMVAULT_DATA_DIR", str(tmp_path / "data"))
    settings = get_settings()
    (settings.data_dir / "inbox").mkdir(parents=True, exist_ok=True)

    init_db()
    with SessionLocal() as session:
        ingest_folder(session, settings.data_dir / "inbox")

