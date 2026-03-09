"""
MemVault ingestion-first package.

This package focuses on scanning local folders, normalizing artifacts,
parsing and summarizing their contents, and persisting them into
SQLite and a pluggable vector index.
"""

__all__ = ["config", "db", "models"]

