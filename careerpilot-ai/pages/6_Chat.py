import streamlit as st

from services import llm, store
from ui.components import need_profile, setup

setup("Chat", "💬")
p = need_profile()
st.session_state.setdefault("msgs", [])
for m in st.session_state.msgs:
    st.chat_message(m["role"]).write(m["text"])
if q := st.chat_input("Ask about your skills or jobs"):
    top = store.jobs()[:3]
    ctx = f"Skills: {', '.join(p['skills'])}. Top jobs: " + "; ".join(f"{j['title']} ({j['score']}%)" for j in top)
    fb = ctx + ". (Add GEMINI_API_KEY for full AI answers.)"
    reply = llm.ask(f"You are a concise career coach. Context: {ctx}\nQuestion: {q}", fb)
    st.session_state.msgs += [{"role": "user", "text": q}, {"role": "assistant", "text": reply}]
    st.rerun()
