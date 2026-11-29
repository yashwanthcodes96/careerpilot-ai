import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from services.matching import match
from services.resume import parse
from services.skills import extract_skills


def test_skills_whole_words():
    assert extract_skills("Built APIs in Python with GitHub") == ["Python", "Git", "APIs"] or set(extract_skills("Python GitHub")) == {"Python", "Git"}
    assert "Java" not in extract_skills("JavaScript") and "JavaScript" in extract_skills("JavaScript")


def test_match_explains():
    score, matched, missing, reasons = match(["Python"], "Python and SQL")
    assert (score, matched, missing) == (50, ["Python"], ["SQL"]) and reasons


def test_parse_txt():
    info = parse("cv.txt", b"Asha Rao\nasha@x.com\n3 years of Python and SQL")
    assert info["name"] == "Asha Rao" and info["email"] == "asha@x.com" and info["years"] == 3
