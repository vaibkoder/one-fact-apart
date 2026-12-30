"""A question used in a second subject. The topic file lists {"from": "incident-clocks-01"} and the original stays the only text.
An id starts with the folder of the subject that holds it. Used by build.py and check.py."""
import glob, json, os
Q = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "questions")
load = lambda f: json.load(open(f, encoding="utf-8"))
kept = {}

def own(subject):
    """The questions a subject holds itself, by id."""
    if subject not in kept:
        kept[subject] = {q["id"]: q for f in sorted(glob.glob(os.path.join(Q, subject, "[0-9]*.json"))) for q in load(f)["questions"] if "id" in q}
    return kept[subject]

def find(i):
    """The original question and its subject's status tag, if any. Stops if there is no such question."""
    subject = i.split("-")[0]
    if i not in own(subject): raise SystemExit(f"copied question not found: {i}")
    return own(subject)[i], load(os.path.join(Q, subject, "about.json")).get("tag")
