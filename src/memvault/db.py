from __future__ import annotations

from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from .config import get_settings


class Base(DeclarativeBase):
    pass


def _make_engine_url(db_path: Path) -> str:
    # sqlite relative path
    return f"sqlite:///{db_path}"


def create_engine_and_session() -> tuple:
    settings = get_settings()
    engine = create_engine(
        _make_engine_url(settings.db_path),
        echo=False,
        future=True,
    )
    SessionLocal = sessionmaker(bind=engine, expire_on_commit=False, autoflush=False)
    return engine, SessionLocal


engine, SessionLocal = create_engine_and_session()


def init_db() -> None:
    from . import models  # noqa: F401

    Base.metadata.create_all(bind=engine)

