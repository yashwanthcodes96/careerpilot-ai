"""Module 2 · Getting jobs from free APIs and RSS (with an offline fallback)."""
import re
import xml.etree.ElementTree as ET

import requests

SAMPLE = [
    {"title": "Python Backend Developer", "company": "Acme Cloud", "url": "https://example.com/1", "source": "sample",
     "description": "Python, SQL, REST APIs, Docker and Git. Unit tests with pytest."},
    {"title": "Data Analyst", "company": "Northwind", "url": "https://example.com/2", "source": "sample",
     "description": "SQL, Excel, Tableau, statistics and clear communication."},
    {"title": "ML Engineer", "company": "Brightlabs", "url": "https://example.com/3", "source": "sample",
     "description": "Python, machine learning, AWS, Docker, statistics and Git."},
    {"title": "Frontend Developer", "company": "Pixel Co", "url": "https://example.com/4", "source": "sample",
     "description": "JavaScript, React, Git, testing and communication."},
]


def _clean(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html or "")).strip()[:1500]


def remotive(q: str) -> list[dict]:  # free JSON API
    r = requests.get("https://remotive.com/api/remote-jobs", params={"search": q, "limit": 15}, timeout=8)
    r.raise_for_status()
    return [{"title": j["title"], "company": j["company_name"], "url": j["url"],
             "description": _clean(j["description"]), "source": "Remotive"} for j in r.json()["jobs"]]


def rss(q: str) -> list[dict]:  # free RSS feed
    r = requests.get("https://weworkremotely.com/remote-jobs.rss", timeout=8)
    r.raise_for_status()
    out = []
    for it in ET.fromstring(r.content).iter("item"):
        title, desc = it.findtext("title", ""), _clean(it.findtext("description", ""))
        if q.lower() in f"{title} {desc}".lower():
            company, _, role = title.partition(":")
            out.append({"title": role.strip() or title, "company": company.strip(), "url": it.findtext("link", ""),
                        "description": desc, "source": "WeWorkRemotely"})
    return out


def fetch_jobs(q: str) -> list[dict]:
    out = []
    for source in (remotive, rss):
        try:
            out += source(q)
        except Exception:  # offline, rate limited, feed changed: keep going
            pass
    return out or SAMPLE
