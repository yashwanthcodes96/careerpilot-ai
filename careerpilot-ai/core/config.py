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
