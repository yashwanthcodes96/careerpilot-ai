"""Module 3 · LangGraph: state, nodes and edges. Seven agents run in order; falls back to a plain loop without langgraph."""
from collections import Counter
from typing import TypedDict

from services import llm, store
from services.jobs import fetch_jobs
from services.matching import match


class S(TypedDict, total=False):  # the shared state every node reads and updates
    query: str
    profile: dict
    jobs: list
    top: list
    gaps: list
    drafts: list
    prep: list
    log: list


def _log(s, msg):
    return s.get("log", []) + [msg]


def profiler(s):
    p = store.profile()
    return {"profile": p, "log": _log(s, f"1 Profiler: {len(p['skills'])} skills loaded")}


def scout(s):
    jobs = fetch_jobs(s["query"])
    return {"jobs": jobs, "log": _log(s, f"2 Scout: {len(jobs)} jobs found")}


def matcher(s):
    rows = []
    for j in s["jobs"]:
        sc, m, x, _ = match(s["profile"]["skills"], f"{j['title']} {j['description']}")
        rows.append({**j, "score": sc, "matched": m, "missing": x})
    store.save_jobs(rows)
    saved = {j["url"]: j for j in store.jobs()}
    top = [saved[r["url"]] for r in sorted(rows, key=lambda r: -r["score"])[:3]]
    return {"top": top, "log": _log(s, f"3 Matcher: best score {top[0]['score']}%" if top else "3 Matcher: no jobs")}


def gap_analyst(s):
    gaps = Counter(x for j in s["top"] for x in j["missing"]).most_common(5)
    return {"gaps": gaps, "log": _log(s, "4 Gap analyst: " + (", ".join(g for g, _ in gaps) or "no gaps"))}


def writer(s):
    drafts = [(j, llm.cover_note(s["profile"], j)) for j in s["top"]]
    return {"drafts": drafts, "log": _log(s, f"5 Writer: {len(drafts)} drafts")}


def coach(s):
    prep = llm.interview_questions(s["top"][0]) if s["top"] else []
    return {"prep": prep, "log": _log(s, f"6 Coach: {len(prep)} practice questions")}


def reviewer(s):  # human-in-the-loop: drafts wait for approval, nothing is ever sent
    for j, body in s["drafts"]:
        store.add_action(j["id"], body)
    store.log_run("; ".join(s["log"]))
    return {"log": _log(s, "7 Reviewer: drafts queued for your approval")}


ORDER = [("profiler", profiler), ("scout", scout), ("matcher", matcher), ("gap_analyst", gap_analyst),
         ("writer", writer), ("coach", coach), ("reviewer", reviewer)]


def run(query: str) -> dict:
    state: S = {"query": query, "log": []}
    try:
        from langgraph.graph import END, START, StateGraph
    except ImportError:
        for _, fn in ORDER:
            state.update(fn(state))
        return state
    g = StateGraph(S)
    for name, fn in ORDER:
        g.add_node(name, fn)
    g.add_edge(START, ORDER[0][0])
    for (a, _), (b, _) in zip(ORDER, ORDER[1:]):
        g.add_edge(a, b)
    g.add_edge(ORDER[-1][0], END)
    return g.compile().invoke(state)
