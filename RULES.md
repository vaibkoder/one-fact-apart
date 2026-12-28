# How the questions are written

One Fact Apart teaches practitioners a statute by contrast. Each question is two client situations that are word for word
the same except for one fact. The player says whether **what they would tell the client** changes, then says why.

## Who plays
Lawyers who already practise in the area and advise companies. Skip the basics. Test the distinctions that catch good lawyers:
exceptions to exceptions, conditions that are easy to forget, a regulation that narrows the Act, a guideline that shows how the
regulator reads it, labels that sound decisive and are not.

## The question being asked is about advice
"Does your advice change?" means: would you tell the client to do something different?
- **Changes**: a different step, document, route, deadline or level of risk. A reader can name what the client now does differently.
- **Stays the same**: the fact looks as if it should matter and does not. The client does the same thing. These are the most
  valuable questions. Between 40% and 50% of each topic. The decoy must be one a practitioner would really be tempted by
  (a certification, a group relationship, a label in the contract, encryption, a job title, a small number), never a random detail.
There must be only one defensible call. If two careful practitioners could disagree about whether the ADVICE changes, fix the
facts or drop the question. If the law differs but the advice does not, the call is "stays the same" and the explanation says so.

## Unsettled law
Where the law is open, the question is still what to tell the client, so there is always a call to make. State the open point
neutrally in `open_note` and give the prudent advice in `advice`. Never say a disputed route is valid or invalid.
- `position: "cautious"`: an open point. The advice takes the safe route if one exists.
- `position: "settled"`: everything else.

## Law
Every legal proposition must be supported by the research packs: stored copies of the statutes, regulations, guidelines and
judgments, with notes on them. The packs are not in this repository. Nothing from memory.
You may invent facts; you may not invent law, sharpen a hedge, drop a condition, or cite something you have not read.
Distinguish the Act and regulations (binding) from guidelines (how the PDPC reads them) and from practice suggestions. When a
guideline carries the point, say "the PDPC's view" or "the guidelines".
For MAS outsourcing, the Banking Act and the Notices bind banks ("must"). Guidelines, FAQs and response papers say what MAS expects
("should"). Say which kind of institution the client is whenever the answer turns on it. A consultation paper is never support.

## One JSON file per topic: questions/<statute>/<nn>-<topic>.json
{ "topic": "transfers", "title": "Overseas transfers", "blurb": "one short sentence on what this round sharpens",
  "questions": [ {
    "id": "pdpa-transfers-01",
    "pre": "text before the difference", "a": "first version", "b": "second version", "post": "text after, or empty",
    "changes": true,
    "reasons": [ {"text": "the correct reason", "right": true},
                 {"text": "a tempting wrong reason", "right": false, "why_not": "one sentence saying why it is wrong"},
                 {"text": "another", "right": false, "why_not": "..."} ],
    "advice_a": "what you tell the client on the first version",
    "advice_b": "what you tell the client on the second version; null when changes is false",
    "law": "the rule that decides it, with its conditions",
    "takeaway": "the point to remember, one sentence",
    "note": "four to six sentences to the client, with citations in line as {1} or {2|short form}",
    "position": "settled", "open_note": null,
    "cites": [ {"label": "PDP Regulations reg 10(3)", "url": "a url recorded in the pack", "kind": "act|regulations|notice|guidelines|case|other"} ],
    "records": ["S107", "M49"],
    "support": [ {"quote": "verbatim passage of 40 to 300 characters from a stored source text or a knowledge base record", "from": "regulations_current.txt"} ]
  } ] }

Limits: `pre`+longest version+`post` 25 to 60 words. `a` and `b` 1 to 14 words each, grammatical in place, similar length.
`advice_*` up to 45 words, starts with what to do. `law` up to 55 words. `takeaway` up to 20 words. Each reason up to 24 words.
- The template guarantees the two halves differ in one place. Do not smuggle in a second change, and do not explain the significance
  of the fact inside the facts ("which is a separate legal entity and so a recipient").
- The three reasons must all argue for the CORRECT call (the player only sees them after calling it correctly). They must be alike in
  length, tone and specificity: the right one must not be the longest, the most hedged, or the only one naming a provision.
  Wrong reasons are real mistakes practitioners make, not silly ones.
- Every question needs at least one `support` quote that carries its deciding rule, copied exactly from the stored text.
- Fictional names, varied. Clients are companies unless the point needs an individual. Singapore commercial settings, varied industries.
- Plain, short, spoken by a careful colleague. British spelling. No em dashes, no slogans, no "it depends".
- Never put record IDs (S107, M49, Q03) in any text the player reads.
- No two questions may test the same point with different names. Vary what the changed fact is: person, purpose, place, time, form, number, document.

## The note to the client
Every answer ends with a `note`: what a partner would tell the client, in one paragraph of 60 to 100 words (about five lines on
the page). It is the text people should be able to repeat in a meeting, so it is written to be said aloud.
- Speak to the client as "you". Start with the answer or the step to take, never with background or the name of a statute.
- Then the reason in ordinary words, then what turns on the changed fact. When the advice changes, cover both situations and name
  them by their facts ("If the file went to your sister company, ..."). When it stays the same, say why the tempting fact does not help.
- Put each citation where it supports the words before it. `{1}` prints and links the first entry in `cites`; `{1|Notice 658 para 6.1}`
  prints a shorter form of the same reference. Use every entry in `cites` at least once. The section numbers in a short form must be
  in the full label.
- The note adds no law. Everything in it must already be in the question's `law`, `advice_*`, `open_note`, reasons or `support`.
  Keep every condition and hedge. "Must" is for statutes, regulations and notices; guidelines and FAQs say what is expected.
- On an open point, say plainly that the point is not settled and give the prudent course. Do not predict the outcome, and do not add
  a view of your own on how much risk to take.
- No greeting, sign-off, "I", firm, name of an adviser, or claim of experience. No padding ("it is important to note").

Run `python3 tools/check.py <statute>` from the one-fact-apart folder. Everything it reports as ERROR must be fixed; read every WARN.
