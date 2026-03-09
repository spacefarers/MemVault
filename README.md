MemVault – Ingestion-First MVP
================================

This repository is an ingestion-first prototype for a local retrieval-based assistant.

The initial scope is **offline ingestion and indexing only**:

- Scan local folders for images and documents.
- Normalize and store artifacts in a managed directory.
- Parse and extract text / metadata.
- Generate summaries and embeddings via a local OpenAI-compatible model server (e.g. Qwen3.5-9B).
- Persist everything into SQLite and a local vector index for later retrieval and chat layers.

## Layout

```text
memvault/
├─ README.md
├─ pyproject.toml
├─ .env.example
├─ .gitignore
├─ data/
│  ├─ inbox/
│  ├─ managed/
│  ├─ parsed/
│  ├─ thumbs/
│  ├─ index/
│  └─ state/
├─ scripts/
│  ├─ ingest_folder.py
│  └─ reindex.py
├─ src/
│  └─ memvault/
│     ├─ config.py
│     ├─ logging.py
│     ├─ db.py
│     ├─ models.py
│     ├─ ingest/
│     ├─ parsers/
│     ├─ extract/
│     ├─ embeddings/
│     ├─ llm/
│     ├─ store/
│     └─ types.py
└─ tests/
```

## Quickstart (once implemented)

1. Configure environment:

```bash
cp .env.example .env
```

2. Install dependencies:

```bash
pip install -e .
```

3. Ingest a folder:

```bash
python -m scripts.ingest_folder ./data/inbox
```

This will scan supported files, normalize them into `data/managed`, parse and summarize content, and write records into the local SQLite database under `data/state`.

