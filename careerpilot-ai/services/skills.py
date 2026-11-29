"""Module 2 · Finding skills in text with regular expressions."""
import re

SKILLS = {
    "Python": ["python"], "SQL": ["sql", "postgres(?:ql)?", "mysql", "sqlite"], "Streamlit": ["streamlit"],
    "Docker": ["docker"], "Git": ["git", "github"], "JavaScript": ["javascript", "js"], "React": ["react(?:\\.js)?"],
    "Machine Learning": ["machine learning", "ml"], "AWS": ["aws", "amazon web services"], "Excel": ["excel"],
    "APIs": ["rest(?:ful)?", "apis?"], "LangGraph": ["langgraph"], "Testing": ["pytest", "unit tests?", "testing"],
    "Statistics": ["statistics", "statistical"], "Tableau": ["tableau"], "Communication": ["communication"],
}
# (?<![\w+#]) / (?![\w+#]) = whole-word match that also protects "C#" / "C++" style tokens
_PATTERNS = {k: re.compile(r"(?<![\w+#])(?:" + "|".join(v) + r")(?![\w+#])", re.I) for k, v in SKILLS.items()}


def extract_skills(text: str) -> list[str]:
    return [skill for skill, rx in _PATTERNS.items() if rx.search(text or "")]
