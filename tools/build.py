#!/usr/bin/env python3
"""Builds index.html from src/ and questions/. The supporting quotations stay in questions/ and are not put in the page.
Usage: build.py                              the whole game, from every subject whose about.json says "ready": true
       build.py --preview SUBJECT OUT.html   one subject on its own, ready or not; index.html is left alone"""
import json, glob, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda p: open(os.path.join(H, p), encoding="utf-8").read()
KEEP = ("id", "pre", "a", "b", "post", "changes", "reasons", "advice_a", "advice_b", "law", "takeaway", "open_note", "note", "cites")
sys.path.insert(0, os.path.join(H, "tools"))
import copies
only, out = None, os.path.join(H, "index.html")
if sys.argv[1:]:
    if len(sys.argv) != 4 or sys.argv[1] != "--preview": sys.exit(__doc__)
    only, out = sys.argv[2], os.path.abspath(sys.argv[3])
# questions/<subject>/about.json: {"order": 1, "name": "...", "asAt": "24 September 2026", "pending": "change ahead, or null", "ready": true}
# "group" is the heading it sits under on the first page; keep a group's subjects next to each other in "order"
# "tag", if any, is a few words on status shown throughout a round, such as "Act not yet in force"
# "pending" is shown under the date on the first page and in the revision notes
subjects = []
for f in glob.glob(os.path.join(H, "questions", "*", "about.json")):
    a = json.load(open(f, encoding="utf-8")); a["id"] = os.path.basename(os.path.dirname(f))
    if a["id"] == only or (not only and a.get("ready")): subjects.append(a)
if not subjects: sys.exit("no such subject, or it has no about.json")
data, held = [], {i for a in subjects for i in copies.own(a["id"])}  # questions printed in full; a copy of one of these is only its id
def page(q):
    if "from" not in q: return {k: q.get(k) for k in KEEP}
    if q["from"] in held: return q["from"]
    held.add(q["from"]); o, tag = copies.find(q["from"])
    return dict({k: o.get(k) for k in KEEP}, **({"tag": tag} if tag else {}))
for a in sorted(subjects, key=lambda a: (a.get("order", 99), a["id"])):
    topics = []
    for f in sorted(glob.glob(os.path.join(H, "questions", a["id"], "[0-9]*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        topics.append({"topic": d["topic"], "title": d["title"], "blurb": d["blurb"], "questions": [page(q) for q in d["questions"]]})
    if topics: data.append({"id": a["id"], "name": a["name"], "group": a.get("group"), "asAt": a["asAt"], "pending": a.get("pending"), "tag": a.get("tag"), "topics": topics})
js = "var DATA=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";"
html = R("src/template.html").replace("/*CSS*/", R("src/style.css")).replace("/*DATA*/", js).replace("/*JS*/", R("src/game.js"))
open(out, "w", encoding="utf-8").write(html)
print(os.path.basename(out), len(html) // 1024, "KB;", {s["id"]: sum(len(t["questions"]) for t in s["topics"]) for s in data}, len(held), "different pairs")
