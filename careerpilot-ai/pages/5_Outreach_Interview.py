import streamlit as st

from services import llm, store
from ui.components import setup

setup("Outreach & interview", "✉️")
t1, t2 = st.tabs(["Approved outreach", "Interview prep"])
with t1:
    done = store.actions("approved")
    for a in done:
        st.markdown(f"**{a['title']}** · {a['company']}")
        st.code(a["body"], language=None)
    if not done:
        st.info("Approve a draft on the Agent page and it shows up here, ready to copy.")
with t2:
    jobs = store.jobs()
    if jobs:
        j = st.selectbox("Job", jobs, format_func=lambda j: f"{j['title']} · {j['company']} ({j['score']}%)")
        if st.button("Generate questions"):
            for i, q in enumerate(llm.interview_questions(j), 1):
                st.write(f"{i}. {q}")
    else:
        st.info("Fetch jobs first.")
