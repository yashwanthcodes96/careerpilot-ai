"""CareerPilot · Dashboard. Run: streamlit run app.py"""
import streamlit as st

from services import store
from ui.components import setup

setup("CareerPilot", "🌅")
st.caption("Resume → matched jobs → agent drafts → you approve → track applications.")
s = store.stats()
c = st.columns(4)
c[0].metric("Skills found", s["skills"])
c[1].metric("Jobs scored", s["jobs"])
c[2].metric("Applications", sum(s["applications"].values()))
c[3].metric("Drafts to review", s["pending"])
st.markdown("""**Start here**
1. **Resume**: upload a PDF, DOCX or TXT (try `sample_resume.txt`).
2. **Jobs**: fetch live jobs and see *why* each one scored what it did.
3. **Agent**: run the seven-agent workflow, then approve or reject its drafts.
4. **Applications**: track status and see analytics.
5. **Outreach & Interview**, **Chat**: polish drafts, practise, ask questions.""")
