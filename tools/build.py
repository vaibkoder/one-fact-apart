#!/usr/bin/env python3
"""Builds index.html from src/ and questions/. The supporting quotations stay in questions/ and are not put in the page."""
import json, glob, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda p: open(os.path.join(H, p), encoding="utf-8").read()
ST = [("pdpa", "Personal Data Protection Act", "24 September 2026"), ("eta", "Electronic Transactions Act", "15 December 2026"),
      ("outsourcing", "MAS outsourcing rules", "24 December 2026")]
# shown under the date on the first page and in the revision notes
PENDING = {"outsourcing": "Change ahead: MAS has consulted on Third-Party Risk Management Guidelines that would replace both sets of Outsourcing Guidelines and cover all third-party services. MAS Notices 658 and 1121 would stay. The new Guidelines had not been issued on that date, so check for them before you rely on a guideline here."}
KEEP = ("id", "pre", "a", "b", "post", "changes", "reasons", "advice_a", "advice_b", "law", "takeaway", "open_note", "note", "cites")
data = []
for sid, name, asat in ST:
    topics = []
    for f in sorted(glob.glob(os.path.join(H, "questions", sid, "*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        topics.append({"topic": d["topic"], "title": d["title"], "blurb": d["blurb"], "questions": [{k: q.get(k) for k in KEEP} for q in d["questions"]]})
    if topics: data.append({"id": sid, "name": name, "asAt": asat, "pending": PENDING.get(sid), "topics": topics})
js = "var DATA=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";"
page = R("src/template.html").replace("/*CSS*/", R("src/style.css")).replace("/*DATA*/", js).replace("/*JS*/", R("src/game.js"))
open(os.path.join(H, "index.html"), "w", encoding="utf-8").write(page)
print("index.html", len(page) // 1024, "KB;", {s["id"]: sum(len(t["questions"]) for t in s["topics"]) for s in data})
