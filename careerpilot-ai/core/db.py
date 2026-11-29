"""Module 2 · Databases with SQLAlchemy and SQLite.
Each browser session gets its own SQLite file (data/visitor_<id>.db), so one person's resume never reaches another visitor.
Files are deleted after VISITOR_TTL_HOURS without changes. A refresh starts a new, empty session."""
import time
import uuid
from functools import lru_cache

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from .config import DATA_DIR, DB_URL, PER_VISITOR, TTL_HOURS


class Base(DeclarativeBase):
    pass


def _visitor_id() -> str:
    import streamlit as st
    return st.session_state.setdefault("_vid", uuid.uuid4().hex[:12])


@lru_cache(maxsize=256)
def _maker(url: str):
    from models import tables  # noqa: F401  (registers the tables)
    engine = create_engine(url, connect_args={"check_same_thread": False} if url.startswith("sqlite") else {})
    Base.metadata.create_all(engine)
    return sessionmaker(engine, expire_on_commit=False)


def _url() -> str:
    if not PER_VISITOR:
        return DB_URL
    DATA_DIR.mkdir(exist_ok=True)
    return f"sqlite:///{DATA_DIR / f'visitor_{_visitor_id()}.db'}"


class _Router:  # same interface as a sessionmaker, but always picks the current visitor's database
    def __call__(self):
        return _maker(_url())()

    def begin(self):
        return _maker(_url()).begin()


Session = _Router()


def _cleanup():
    if not (PER_VISITOR and DATA_DIR.exists()):
        return
    for f in DATA_DIR.glob("visitor_*.db"):
        try:
            if time.time() - f.stat().st_mtime > TTL_HOURS * 3600:
                f.unlink()
        except OSError:
            pass


def init_db():
    _cleanup()
    _maker(_url())
