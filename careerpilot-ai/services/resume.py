"""Module 2 · Reading resumes: PDF, DOCX and heuristics."""
import io
import re

from .skills import extract_skills


def read_text(name: str, data: bytes) -> str:
    n = name.lower()
    if n.endswith(".pdf"):
        from pypdf import PdfReader
        return "\n".join(p.extract_text() or "" for p in PdfReader(io.BytesIO(data)).pages)
    if n.endswith(".docx"):
        from docx import Document
        return "\n".join(p.text for p in Document(io.BytesIO(data)).paragraphs)
    return data.decode("utf-8", "ignore")


def parse(name: str, data: bytes) -> dict:
    text = read_text(name, data)
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    email = re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text)
    years = [int(y) for y in re.findall(r"(\d{1,2})\+?\s*years", text, re.I)]
    return {"name": lines[0][:80] if lines else "", "email": email.group(0) if email else "",
            "years": max(years, default=0), "skills": extract_skills(text), "text": text}
