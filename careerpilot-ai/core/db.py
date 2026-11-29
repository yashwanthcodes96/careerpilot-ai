"""Module 2 · Databases with SQLAlchemy and SQLite."""
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from .config import DB_URL


class Base(DeclarativeBase):
    pass


engine = create_engine(DB_URL, connect_args={"check_same_thread": False} if DB_URL.startswith("sqlite") else {})
Session = sessionmaker(engine, expire_on_commit=False)


def init_db():
    from models import tables  # noqa: F401  (registers the tables)
    Base.metadata.create_all(engine)
