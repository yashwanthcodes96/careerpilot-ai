"""Module 3 · Reusable UI components shared by every page."""
import streamlit as st

from core.config import PER_VISITOR
from core.db import init_db
from services import store

CSS = """<style>
.card{background:#fff;border:1px solid #F0D5BE;border-left:6px solid #C8553D;border-radius:14px;padding:.7rem 1rem;margin:.4rem 0}
.tag{display:inline-block;background:#FBE9D7;color:#8A3A28;border-radius:999px;padding:.1rem .7rem;margin:.15rem;font-size:.85rem}
</style>"""


def setup(title: str, icon: str = "🌅"):
    st.set_page_config(page_title=f"CareerPilot · {title}", page_icon=icon, layout="wide")
    st.markdown(CSS, unsafe_allow_html=True)
    init_db()
    st.sidebar.caption("🔒 Your data is private to this browser session." if PER_VISITOR
                       else "⚠️ Shared mode: everyone who opens this app sees the same data.")
    st.title(f"{icon} {title}")


def tags(items):
    st.markdown(" ".join(f'<span class="tag">{i}</span>' for i in items) or "–", unsafe_allow_html=True)


def need_profile() -> dict:
    p = store.profile()
    if not p:
        st.warning("Upload your resume first on the **Resume** page.")
        st.stop()
    return p
