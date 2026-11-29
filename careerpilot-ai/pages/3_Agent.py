import streamlit as st

from agents.graph import run
from services import store
from ui.components import need_profile, setup

setup("Agent workspace", "🤖")
p = need_profile()
q = st.text_input("What should the agents search for?", value=(p["skills"] or ["python"])[0].lower())
if st.button("Run agent", type="primary"):
    with st.spinner("Seven agents working…"):
        out = run(q)
    for line in out["log"]:
        st.write(line)
    if out.get("gaps"):
        st.info("Skills to learn next: " + ", ".join(f"{g} ({n} jobs)" for g, n in out["gaps"]))
st.subheader("Drafts waiting for your approval")
for a in store.actions("pending"):
    with st.container(border=True):
        st.markdown(f"**{a['title']}** · {a['company']}")
        body = st.text_area("Edit if you like", a["body"], key=f"b{a['id']}", height=150)
        c1, c2, _ = st.columns([1, 1, 6])
        if c1.button("Approve", key=f"ok{a['id']}"):
            store.set_action(a["id"], "approved", body)
            st.rerun()
        if c2.button("Reject", key=f"no{a['id']}"):
            store.set_action(a["id"], "rejected")
            st.rerun()
st.caption("Human in the loop: the app never sends anything. Approved drafts are yours to copy.")
