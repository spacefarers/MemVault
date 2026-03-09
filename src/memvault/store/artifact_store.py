from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from sqlalchemy.orm import Session

from .. import models


def upsert_artifact(
    db: Session,
    *,
    file_path: Path,
    sha256: str,
    artifact_type: str,
    mime_type: str,
    source_folder: Optional[Path] = None,
) -> models.Artifact:
    existing = (
        db.query(models.Artifact)
        .filter_by(file_path=str(file_path), sha256=sha256)
        .one_or_none()
    )
    now = datetime.now(timezone.utc)
    if existing:
        existing.ingested_at = now
        return existing

    artifact = models.Artifact(
        file_path=str(file_path),
        artifact_type=artifact_type,
        mime_type=mime_type,
        sha256=sha256,
        source_folder=str(source_folder) if source_folder else None,
        created_at=now,
        ingested_at=now,
        status="ingested",
    )
    db.add(artifact)
    return artifact

