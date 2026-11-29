from collections import Counter

import streamlit as st

from services import store
from ui.components import setup

setup("Applications & analytics", "📋")
STATUS = ["Saved", "Applied", "Interview", "Offer", "Rejected"]
apps = store.applications()
if not apps:
    st.info("No tracked jobs yet. Use **Track this job** on the Jobs page.")
for a in apps:
    c1, c2 = st.columns([4, 1])
    c1.markdown(f"**{a['title']}** · {a['company']} · match {a['score']}%")
    new = c2.selectbox("Status", STATUS, STATUS.index(a["status"]), key=f"s{a['id']}", label_visibility="collapsed")
    if new != a["status"]:
        store.set_status(a["id"], new)
        st.rerun()
if apps:
    st.subheader("Analytics")
    st.bar_chart(dict(Counter(a["status"] for a in apps)))
    st.metric("Average match score", f"{round(sum(a['score'] for a in apps) / len(apps))}%")
