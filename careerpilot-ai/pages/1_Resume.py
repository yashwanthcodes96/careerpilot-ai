import streamlit as st

from services import store
from services.resume import parse
from ui.components import setup, tags

setup("Resume", "📄")
up = st.file_uploader("PDF, DOCX or TXT", type=["pdf", "docx", "txt"])
pasted = st.text_area("…or paste your resume text", height=140)
if st.button("Parse & save", type="primary"):
    if up or pasted.strip():
        info = parse(up.name, up.getvalue()) if up else parse("paste.txt", pasted.encode())
        store.save_profile(info["name"], info["email"], info["text"], info["skills"])
        st.success(f"Saved {info['name'] or 'profile'} · {info['years']} yrs experience · {info['email'] or 'no email found'}")
    else:
        st.error("Upload a file or paste some text first.")
p = store.profile()
if p:
    st.subheader("Skills found")
    tags(p["skills"])
    st.caption("Skills come from regex matching, so you can check exactly what was detected.")
    if st.button("Delete my data"):
        store.wipe()
        st.rerun()
