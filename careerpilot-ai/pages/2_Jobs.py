import streamlit as st

from services import store
from services.jobs import fetch_jobs
from services.matching import match
from ui.components import need_profile, setup, tags

setup("Jobs", "🔎")
p = need_profile()
q = st.text_input("Search", value=(p["skills"] or ["python"])[0].lower())
if st.button("Fetch & score", type="primary"):
    with st.spinner("Fetching jobs…"):
        rows = []
        for j in fetch_jobs(q):
            sc, m, x, _ = match(p["skills"], f"{j['title']} {j['description']}")
            rows.append({**j, "score": sc, "matched": m, "missing": x})
        store.save_jobs(rows)
for j in store.jobs():
    with st.expander(f"{j['score']}% · {j['title']} · {j['company']}"):
        for r in match(p["skills"], f"{j['title']} {j['description']}")[3]:
            st.write("•", r)
        tags(j["missing"])
        st.caption(f"Source: {j['source']} · {j['url']}")
        if st.button("Track this job", key=f"t{j['id']}"):
            store.track(j["id"])
            st.toast("Added to Applications")
