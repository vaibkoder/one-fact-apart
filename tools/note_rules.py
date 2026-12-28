"""What a `note` must satisfy (see RULES.md, "The note to the client"). Used by check.py."""
import re
MARK = re.compile(r"\{(\d+)(?:\|([^{}]+))?\}")
WORDS = {"two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "ten": "10", "twelve": "12", "thirty": "30"}

def plain(q):
    """The note as the player reads it."""
    return MARK.sub(lambda m: m.group(2) or q["cites"][int(m.group(1)) - 1]["label"], q["note"])

def problems(q):
    n, out = q.get("note") or "", []
    if not n: return ["no note"]
    cites = q["cites"]
    used = set()
    for num, short in MARK.findall(n):
        k = int(num)
        if not 1 <= k <= len(cites): out.append(f"marker {{{num}}} has no matching citation"); continue
        used.add(k)
        lab = cites[k - 1]["label"]
        lost = [t for t in re.findall(r"\d+[A-Z]*", short) if t not in re.findall(r"\d+[A-Z]*", lab)] if short else []
        if lost: out.append(f"short citation '{short}' has {lost}, not in '{lab}'")
    if re.search(r"[{}]", MARK.sub("", n)): out.append("broken citation marker")
    left = [k for k in range(1, len(cites) + 1) if k not in used]
    if left: out.append(f"citations never used in the note: {left}")
    if any("|" not in m.group(0) and len(cites[int(m.group(1)) - 1]["label"]) > 45 for m in MARK.finditer(n) if 1 <= int(m.group(1)) <= len(cites)):
        out.append("a long citation label is used in full; give a short form, {1|short form}")
    t = MARK.sub("", n)
    w = len(t.split())
    if not 55 <= w <= 105: out.append(f"{w} words; limit 60 to 100")
    s = len(re.findall(r"[.?!](?=\s|$)", re.sub(r"\b(s|ss|para|paras|v|No|Pte|Ltd|Pt|reg|L|S)\.", r"\1", t)))
    if not 3 <= s <= 7: out.append(f"{s} sentences; aim for 4 to 6")
    known = " ".join(str(q.get(k) or "") for k in ("pre", "a", "b", "post", "advice_a", "advice_b", "law", "takeaway", "open_note"))
    known += " ".join(r["text"] + " " + (r.get("why_not") or "") for r in q["reasons"]) + " ".join(c["label"] for c in cites) + " ".join(x["quote"] for x in q.get("support") or [])
    known = known.replace(",", "").lower()
    for d in re.findall(r"\d+[A-Z]*", t.replace(",", "")):
        if d.lower() not in known and not any(v == d and re.search(rf"\b{k}\b", known) for k, v in WORDS.items()): out.append(f"number '{d}' is not in the question")
    if "\u2014" in n: out.append("em dash")
    if re.search(r"\b(it depends|Dear|kind regards|our firm|this firm|in my experience|in our experience|as your lawyers?|happy to discuss|version A|version B|both versions|either version|the question|the player)\b", t, re.I): out.append("phrase not allowed in a note")
    if re.search(r"\bI\b", t): out.append("uses 'I'")
    if "\n" in n: out.append("one paragraph only")
    return out
