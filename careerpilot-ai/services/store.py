"""Module 2 · The service layer: the only functions pages call to touch the database."""
from collections import Counter

from sqlalchemy import delete, select

from core.db import Session
from models.tables import Action, AgentRun, Application, Job, Profile


def _d(o):
    return {c.name: getattr(o, c.name) for c in o.__table__.columns}


def profile():
    with Session() as s:
        p = s.scalars(select(Profile)).first()
        return _d(p) if p else None


def save_profile(name, email, text, skills):
    with Session.begin() as s:
        s.execute(delete(Profile))
        s.add(Profile(name=name, email=email, text=text, skills=skills))


def save_jobs(rows):
    with Session.begin() as s:
        for r in rows:
            job = s.scalars(select(Job).where(Job.url == r["url"])).first()
            if job:
                for k, v in r.items():
                    setattr(job, k, v)
            else:
                s.add(Job(**r))


def jobs():
    with Session() as s:
        return sorted((_d(j) for j in s.scalars(select(Job))), key=lambda j: -j["score"])


def track(job_id):
    with Session.begin() as s:
        if not s.scalars(select(Application).where(Application.job_id == job_id)).first():
            s.add(Application(job_id=job_id))


def applications():
    with Session() as s:
        rows = s.execute(select(Application, Job).join(Job, Job.id == Application.job_id)).all()
        return [{**_d(a), "title": j.title, "company": j.company, "score": j.score} for a, j in rows]


def set_status(app_id, status):
    with Session.begin() as s:
        s.get(Application, app_id).status = status


def add_action(job_id, body, kind="cover_note"):
    with Session.begin() as s:
        s.add(Action(job_id=job_id, body=body, kind=kind))


def actions(status=None):
    with Session() as s:
        q = select(Action, Job).join(Job, Job.id == Action.job_id)
        if status:
            q = q.where(Action.status == status)
        return [{**_d(a), "title": j.title, "company": j.company} for a, j in s.execute(q).all()]


def set_action(action_id, status, body=None):
    with Session.begin() as s:
        a = s.get(Action, action_id)
        a.status = status
        if body is not None:
            a.body = body


def log_run(summary):
    with Session.begin() as s:
        s.add(AgentRun(summary=summary))


def stats():
    return {"jobs": len(jobs()), "applications": Counter(a["status"] for a in applications()),
            "pending": len(actions("pending")), "skills": len((profile() or {}).get("skills", []))}


def wipe():
    with Session.begin() as s:
        for m in (Action, Application, Job, Profile, AgentRun):
            s.execute(delete(m))
