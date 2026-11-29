"""Module 2 · Explainable job matching: every score comes with its reasons."""
from .skills import extract_skills


def match(profile_skills: list[str], job_text: str):
    need = extract_skills(job_text)
    if not need:
        return 0, [], [], ["No recognisable skills found in this posting."]
    have = set(profile_skills)
    matched = [s for s in need if s in have]
    missing = [s for s in need if s not in have]
    score = round(100 * len(matched) / len(need))
    reasons = [f"{len(matched)} of {len(need)} skills the posting asks for are on your resume."]
    if matched:
        reasons.append("Strengths: " + ", ".join(matched))
    if missing:
        reasons.append("To learn: " + ", ".join(missing))
    return score, matched, missing, reasons
