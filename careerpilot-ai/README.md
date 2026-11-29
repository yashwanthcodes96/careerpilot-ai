# CareerPilot (Sunrise edition)
Streamlit · SQLAlchemy/SQLite · LangGraph · Gemini (optional) · free job APIs/RSS. Lesson-by-lesson map: `docs/COURSE_MAP.md`.

## Run locally
```bash
python -m venv .venv && .venv\Scripts\activate     # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env                              # optional: add GEMINI_API_KEY
streamlit run app.py
```
Try it: Resume → upload `sample_resume.txt` → Agent → Run agent → approve a draft.
Without a key or internet it uses offline templates and sample jobs. Tests: `pytest`.

## Deploy (Streamlit Community Cloud)
Push to GitHub, create the app at share.streamlit.io with main file `app.py`, and add `GEMINI_API_KEY = "..."` under Secrets.
The free tier resets SQLite on restart and all visitors share one database, so for public use set `DATABASE_URL` to a hosted PostgreSQL (and add `psycopg[binary]`) and add a login first.
