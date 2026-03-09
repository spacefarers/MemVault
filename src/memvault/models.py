from __future__ import annotations

from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .db import Base


class Artifact(Base):
    __tablename__ = "artifacts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    file_path: Mapped[str] = mapped_column(String, unique=False, nullable=False, index=True)
    artifact_type: Mapped[str] = mapped_column(String(32), nullable=False)
    mime_type: Mapped[str] = mapped_column(String(128), nullable=False)
    sha256: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    source_folder: Mapped[str | None] = mapped_column(String, nullable=True)
    page_count: Mapped[int | None] = mapped_column(Integer, nullable=True)
    thumbnail_path: Mapped[str | None] = mapped_column(String, nullable=True)
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="pending")

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    ingested_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    chunks: Mapped[list["ArtifactChunk"]] = relationship(
        "ArtifactChunk", back_populates="artifact", cascade="all, delete-orphan"
    )
    metadata: Mapped["ArtifactMetadata"] = relationship(
        "ArtifactMetadata", back_populates="artifact", uselist=False, cascade="all, delete-orphan"
    )
    embeddings: Mapped[list["ArtifactEmbedding"]] = relationship(
        "ArtifactEmbedding", back_populates="artifact", cascade="all, delete-orphan"
    )


class ArtifactChunk(Base):
    __tablename__ = "artifact_chunks"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    artifact_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("artifacts.id"), nullable=False, index=True
    )
    chunk_index: Mapped[int] = mapped_column(Integer, nullable=False)
    chunk_type: Mapped[str] = mapped_column(String(32), nullable=False, default="page_text")
    content: Mapped[str] = mapped_column(Text, nullable=False)
    page_num: Mapped[int | None] = mapped_column(Integer, nullable=True)
    bbox_json: Mapped[str | None] = mapped_column(Text, nullable=True)
    token_count: Mapped[int | None] = mapped_column(Integer, nullable=True)

    artifact: Mapped[Artifact] = relationship("Artifact", back_populates="chunks")
    embeddings: Mapped[list["ArtifactEmbedding"]] = relationship(
        "ArtifactEmbedding", back_populates="chunk", cascade="all, delete-orphan"
    )


class ArtifactMetadata(Base):
    __tablename__ = "artifact_metadata"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    artifact_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("artifacts.id"), nullable=False, unique=True
    )

    title: Mapped[str | None] = mapped_column(String, nullable=True)
    summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    keywords_json: Mapped[str | None] = mapped_column(Text, nullable=True)
    entities_json: Mapped[str | None] = mapped_column(Text, nullable=True)
    dates_json: Mapped[str | None] = mapped_column(Text, nullable=True)
    doc_kind: Mapped[str | None] = mapped_column(String(64), nullable=True)
    app_hint: Mapped[str | None] = mapped_column(String(128), nullable=True)
    ocr_text_full: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    updated_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    artifact: Mapped[Artifact] = relationship("Artifact", back_populates="metadata")


class ArtifactEmbedding(Base):
    __tablename__ = "artifact_embeddings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    artifact_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("artifacts.id"), nullable=False, index=True
    )
    chunk_id: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("artifact_chunks.id"), nullable=True, index=True
    )

    embedding_type: Mapped[str] = mapped_column(String(32), nullable=False)
    model_name: Mapped[str] = mapped_column(String(128), nullable=False)
    vector_ref: Mapped[str] = mapped_column(String(256), nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )

    artifact: Mapped[Artifact] = relationship("Artifact", back_populates="embeddings")
    chunk: Mapped[ArtifactChunk | None] = relationship(
        "ArtifactChunk", back_populates="embeddings"
    )

