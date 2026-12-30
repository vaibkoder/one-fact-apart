#!/usr/bin/env python3
"""Checks question files against RULES.md and, where the research packs are present, against their sources.
Usage: check.py SUBJECT [TOPIC]    SUBJECT is a folder in questions/; TOPIC limits it to the file for that topic"""
import json, re, sys, glob, os, collections
import note_rules, copies
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
st = sys.argv[1] if len(sys.argv) > 1 and os.path.isdir(os.path.join(HERE, "questions", sys.argv[1])) else sys.exit(__doc__)
only = sys.argv[2] if len(sys.argv) > 2 else None
# packs.local.json is not published. It says where the research packs are: {"pdpa": [{"kb": "file.json", "sources": "folder"}, ...], ...}
# A subject may have several packs. One that has not been built yet is skipped.
LOCAL = os.path.join(HERE, "tools", "packs.local.json")
at = lambda p: os.path.join(HERE, p)
pack = [p for p in json.load(open(LOCAL)).get(st, []) if os.path.exists(at(p["kb"]))] if os.path.exists(LOCAL) else []
kb, srcs = [json.load(open(at(p["kb"]))) for p in pack], []
for p in pack:
    srcs += [f for f in glob.glob(at(p["sources"]) + "/**/*", recursive=True) if f.endswith((".txt", ".html")) and "/commentary/" not in f]

def norm(s):
    s = re.sub(r"<[^>]+>", " ", s)
    for a, b in (("\u2018", "'"), ("\u2019", "'"), ("\u201c", '"'), ("\u201d", '"'), ("\u2013", "-"), ("\u2014", "-"), ("\u2011", "-"), ("\u00a0", " "), ("\u00ad", "")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip().lower()
urls, strings, ids = set(), [], set()
def walk(o):
    if isinstance(o, dict):
        if "id" in o: ids.add(o["id"])
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
    elif isinstance(o, str):
        if o.startswith("http"): urls.add(o)
        else: strings.append(o)
walk(kb)
corpus = {p: norm(open(p, errors="ignore").read()) for p in srcs}
kbtext = norm(" \n ".join(strings))
stems = {u.split("#")[0].split("?")[0] for u in urls}
errors, warns, seen, qs, weak, copied = [], [], set(), [], [], set()
wc = lambda s: len((s or "").split())
files = sorted(glob.glob(os.path.join(HERE, "questions", st, f"[0-9]*-{only}.json" if only else "[0-9]*.json")))
for f in files:
    name = os.path.basename(f)
    try: d = json.load(open(f))
    except Exception as e: errors.append(f"{name}: not valid JSON: {e}"); continue
    for k in ("topic", "title", "blurb", "questions"):
        if not d.get(k): errors.append(f"{name}: missing {k}")
    L = d.get("questions") or []
    # {"from": id} is a question copied from another subject: its text is checked here as well, its sources only in its own subject. Mend it where the original is
    for n, q in enumerate(L):
        if "from" not in q: continue
        if len(q) > 1: errors.append(f"{name}: a copy has only \"from\": {q['from']}")
        if q["from"].split("-")[0] == st: errors.append(f"{name}: {q['from']} is already in this subject")
        L[n] = copies.find(q["from"])[0]; copied.add(q["from"])
    same = sum(1 for q in L if q.get("changes") is False)
    if L and not .35 <= same / len(L) <= .55: warns.append(f"{name}: {same}/{len(L)} stay the same; aim for 40-50%")
    for q in L:
        i = q.get("id", name + ":?"); E = lambda m: errors.append(f"{i}: {m}"); W = lambda m: warns.append(f"{i}: {m}")
        qs.append(q)
        if i in seen: E("duplicate id")
        seen.add(i)
        if i not in copied and not i.startswith(f"{st}-{d.get('topic')}-"): E("id must be <statute>-<topic>-<nn>")
        for k in ("pre", "a", "b", "advice_a", "law", "takeaway", "cites", "records", "support", "reasons"):
            if not q.get(k): E(f"missing {k}")
        if not isinstance(q.get("changes"), bool): E("changes must be true or false")
        if q.get("changes") and not q.get("advice_b"): E("changes but no advice_b")
        if q.get("changes") is False and q.get("advice_b"): E("stays the same but has advice_b")
        if norm(q.get("a", "")) == norm(q.get("b", "")): E("a and b are identical")
        own = pack and i not in copied
        n = wc(q.get("pre")) + max(wc(q.get("a")), wc(q.get("b"))) + wc(q.get("post"))
        if not 20 <= n <= 66: E(f"facts are {n} words; limit 25-60")
        for k, m in (("a", 14), ("b", 14), ("advice_a", 48), ("advice_b", 48), ("law", 60), ("takeaway", 22)):
            if wc(q.get(k)) > m: E(f"{k} is {wc(q.get(k))} words; max {m}")
        R = q.get("reasons") or []
        if len(R) != 3 or sum(1 for r in R if r.get("right")) != 1: E("needs three reasons, exactly one right")
        for r in R:
            if wc(r.get("text")) > 26: E("a reason is over 24 words")
            if not r.get("right") and not r.get("why_not"): E("wrong reason without why_not")
        if q.get("position") not in ("settled", "cautious"): E("bad position")
        if q.get("position") == "cautious" and not q.get("open_note"): E("open point without open_note")
        for c in q.get("cites") or []:
            u = c.get("url", "")
            if not own: pass
            elif u.split("#")[0].split("?")[0] not in stems: E(f"url not in the pack: {u}")
            elif u not in urls: W(f"url differs from the pack's exact link: {u[:110]}")
            if c.get("kind") not in ("act", "regulations", "notice", "guidelines", "case", "other"): E("bad cite kind")
        for r in q.get("records") or []:
            if own and r not in ids: E(f"no such record {r}")
        src = False
        for s in q.get("support") or []:
            t = norm(s.get("quote", ""))
            if len(t) < 35: E("support quote too short"); continue
            hit = [k for k, v in corpus.items() if t in v]
            if hit or not own: src = True
            elif t not in kbtext: E(f"support quote not found anywhere: {s.get('quote','')[:90]}")
        if not src: weak.append(i)
        for m in note_rules.problems(q): E("note: " + m)
        text = " ".join(str(q.get(k) or "") for k in ("pre", "a", "b", "post", "advice_a", "advice_b", "law", "takeaway", "open_note", "note")) + " ".join(r.get("text", "") + " " + (r.get("why_not") or "") for r in R)
        if re.search(r"\b[SMQGFWK]\d{2,3}\b", text): W("looks like a record id in player text")
        if "\u2014" in text: E("em dash")
        if re.search(r"\bit depends\b", text, re.I): E("says 'it depends'")
def sig(q): return set(re.findall(r"[a-z]{4,}", (q.get("pre", "") + " " + q.get("a", "") + " " + q.get("b", "") + " " + q.get("post", "")).lower()))
S = [(q.get("id"), sig(q)) for q in qs]
for x in range(len(S)):
    for y in range(x + 1, len(S)):
        if S[x][1] and S[y][1] and len(S[x][1] & S[y][1]) / len(S[x][1] | S[y][1]) > .5: warns.append(f"near-duplicates? {S[x][0]} / {S[y][0]}")
longest = sum(1 for q in qs if len(q.get("reasons") or []) == 3 and max(q["reasons"], key=lambda r: len(r.get("text", ""))).get("right"))
if qs and longest / len(qs) > .42: warns.append(f"the right reason is the longest in {longest}/{len(qs)}; should be about a third")
shortest = sum(1 for q in qs if len(q.get("reasons") or []) == 3 and min(q["reasons"], key=lambda r: len(r.get("text", ""))).get("right"))
if len(qs) > 20 and shortest / len(qs) > .42: warns.append(f"the right reason is the shortest in {shortest}/{len(qs)}; should be about a third")
used = {r for q in qs for r in q.get("records") or []}
for e in errors: print("ERROR", e)
for w in warns: print("WARN ", w)
print(f"\n{st}: {len(qs)} questions in {len(files)} topics; {sum(1 for q in qs if q.get('changes') is False)} stay the same; positions {dict(collections.Counter(q.get('position') for q in qs))}")
if copied: print(f"{len(copied)} of them copied from other subjects")
print(f"{len(errors)} errors, {len(warns)} warnings")
if pack:
    print("supported only by a research note, not source text:", " ".join(weak) or "none")
    print("mechanisms not yet used:", " ".join(sorted(m["id"] for k in kb for m in k.get("mechanisms", []) if m["id"] not in used)) or "none")
else: print("Research packs not found: links and supporting quotations were not checked against the sources.")
sys.exit(bool(errors))
