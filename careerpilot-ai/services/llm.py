"""Module 3 · LLM basics + prompt engineering for structured output. Works offline via fallbacks.
Privacy: prompts carry skills and job text only, never the full resume."""
import json
import re

from core import config


def ask(prompt: str, fallback: str = "") -> str:
    if not config.GEMINI_KEY:
        return fallback
    try:
        from google import genai
        return genai.Client(api_key=config.GEMINI_KEY).models.generate_content(model=config.MODEL, contents=prompt).text or fallback
    except Exception:
        return fallback


def cover_note(p: dict, j: dict) -> str:
    fb = (f"Hi {j['company']} team,\n\nI'm interested in the {j['title']} role. My background covers "
          f"{', '.join(j['matched'][:4]) or 'relevant skills'}, and I'm keen to grow in {', '.join(j['missing'][:2]) or 'new areas'}. "
          f"Could we talk?\n\n{p.get('name') or 'Candidate'}")
    return ask(f"Write a friendly 90-word cover note for a {j['title']} role at {j['company']}. Candidate skills: "
               f"{', '.join(j['matched'])}. Gaps to be honest about: {', '.join(j['missing'])}. No placeholders.", fb)


def interview_questions(j: dict) -> list[str]:
    fb = [f"Tell me about your experience with {s}." for s in (j["matched"] or ["your last project"])[:3]]
    fb += [f"How would you get up to speed on {s}?" for s in j["missing"][:2]]
    raw = ask(f"Return ONLY a JSON array of 5 short interview questions for a {j['title']} role needing "
              f"{', '.join(j['matched'] + j['missing'])}. No prose, no markdown.")
    m = re.search(r"\[.*\]", raw, re.S)  # tolerate stray text around the JSON
    try:
        return [str(q) for q in json.loads(m.group(0))] if m else fb
    except Exception:
        return fb
