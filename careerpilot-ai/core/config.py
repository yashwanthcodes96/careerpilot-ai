import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
try:  # optional .env support for local runs
    from dotenv import load_dotenv; load_dotenv(ROOT / ".env")
except ImportError:
    pass
DB_URL = os.getenv("DATABASE_URL") or f"sqlite:///{ROOT / 'careerpilot.db'}"
GEMINI_KEY = os.getenv("GEMINI_API_KEY", "")  # Streamlit secrets are exposed as env vars too
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
# Private data per visitor (SQLite only). Set PER_VISITOR_DATA=false for one shared database on your own laptop.
PER_VISITOR = os.getenv("PER_VISITOR_DATA", "true").lower() not in ("false", "0", "no") and DB_URL.startswith("sqlite")
DATA_DIR = ROOT / "data"
TTL_HOURS = float(os.getenv("VISITOR_TTL_HOURS", "6"))
