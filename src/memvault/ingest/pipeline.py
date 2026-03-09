from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import List

from sqlalchemy.orm import Session

from ..embeddings.local import OpenAICompatibleEmbeddingClient
from ..logging import get_logger
from ..llm.openai_compatible import OpenAICompatibleLLMClient
from .. import models
from ..parsers.base import DocumentParser, ParsedDocument
from ..parsers.chunking import chunk_pages
from ..parsers.text import TextParser
from ..store import artifact_store, vector_store
from .fingerprint import sha256_file
from .scanner import scan_folder
from .storage import normalize_to_managed


logger = get_logger("memvault.ingest.pipeline")


def _get_parsers() -> List[DocumentParser]:
    # For now we only support text-like documents.
    return [TextParser()]


def _select_parser(path: Path, parsers: List[DocumentParser]) -> DocumentParser | None:
    for parser in parsers:
        if parser.can_handle(path):
            return parser
    return None


def ingest_folder(db: Session, folder: Path) -> None:
    """
    Ingest all supported files under folder into the local store.
    """
    files = scan_folder(folder)
    if not files:
        logger.info("No supported files found in %s", folder)
        return

    logger.info("Found %d files to ingest under %s", len(files), folder)

    parsers = _get_parsers()
    llm_client = OpenAICompatibleLLMClient()
    embed_client = OpenAICompatibleEmbeddingClient()

    for path in files:
        logger.info("Ingesting %s", path)
        managed_path = normalize_to_managed(path)
        digest = sha256_file(managed_path)

        artifact = artifact_store.upsert_artifact(
            db,
            file_path=managed_path,
            sha256=digest,
            artifact_type="text",  # refined later by MIME detection
            mime_type="text/plain",
            source_folder=folder,
        )

        parser = _select_parser(managed_path, parsers)
        if not parser:
            logger.warning("No parser for %s, skipping", managed_path)
            continue

        parsed: ParsedDocument = parser.parse(managed_path)
        chunks_text = chunk_pages(parsed.pages)

        chunk_models: list[models.ArtifactChunk] = []
        for idx, content in enumerate(chunks_text):
            chunk = models.ArtifactChunk(
                artifact=artifact,
                chunk_index=idx,
                chunk_type="page_text",
                content=content,
            )
            chunk_models.append(chunk)
            db.add(chunk)

        # Naive metadata and summary using LLM
        full_text = "\n\n".join(parsed.pages)
        summary = llm_client.summarize_document(full_text)
        now = datetime.now(timezone.utc)

        metadata = models.ArtifactMetadata(
            artifact=artifact,
            title=summary.title,
            summary=summary.summary,
            created_at=now,
        )
        db.add(metadata)

        db.flush()

        # Embeddings
        vectors = embed_client.embed_text(chunks_text)
        chunk_ids = [c.id for c in chunk_models]
        vector_refs = vector_store.store_embeddings(artifact.id, chunk_ids, vectors)

        for chunk_id, ref in zip(chunk_ids, vector_refs):
            emb = models.ArtifactEmbedding(
                artifact_id=artifact.id,
                chunk_id=chunk_id,
                embedding_type="text",
                model_name="auto",
                vector_ref=ref,
                created_at=now,
            )
            db.add(emb)

        db.commit()
        logger.info("Completed ingest for %s (artifact_id=%s)", managed_path, artifact.id)

