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

Conventions for particular subjects:
- For NRIC questions, the PDPA binds ("must"). The PDPC's NRIC guidelines, FAQs and joint advisory with CSA give its view ("should"). The MOH guidelines speak only to healthcare service providers.
- Cite a decision by short name, neutral citation and paragraph, for example "Courts [2026] SGPDPC 2 at [30]". Use the case number where a decision has no neutral citation, for example "Singtel, Case No DP-2102-B7878". Write "the PDPC has said" or "the PDPC found" for the regulator and "has held" for a court. If a decision applied an earlier version of the Act and the difference matters, say so.
- For the Digital Infrastructure Act, say that the Act or Part is not yet in force in the note and in `law`, or set the facts after it has started. Say 'must' only for what the Act will require 'once in force'. MDDI's speeches and consultation outcome show intention and are never support for what the law is; name them as MDDI's statements. IMDA's Advisory Guidelines are voluntary ('should'). The Cybersecurity Act, its regulations and CSA's codes bind now, except Part 3D and the 2024 Third Schedule.
- For MAS technology risk, the Notices bind the class of institution each one names ("must"), and breach is an offence under section 29 of the Financial Services and Markets Act 2022. Guidelines, FAQs, circulars and responses to feedback say what MAS expects or how it reads a Notice ("should", "MAS expects", "MAS has said"). Each sector has its own Notice, so cite the one for the client in the facts.
- For the MAS AI Guidelines, the Guidelines and MAS's response paper say what MAS expects ("should"). Only Notice FSM-N05 (banks) and the Financial Services and Markets Act 2022 bind ("must"). Cite the November 2025 consultation draft for nothing.
- For health information, the Acts and regulations bind ("must"). MOH's NEHR Guidelines, FAQs, Cyber and Data Security Essentials, circulars and Data Portability Code, and the PDPC's healthcare guidelines, are guidance ("should", "expects"). MOH's NEHR Directive binds by contract, through the NEHR agreement, until 4 January 2027. Every answer states whether the rule is in force now, starts on 4 January 2027 or has no start date.
- For cross-border questions, the PDPA, the PDP Regulations, the GDPR and the UK GDPR bind ("must"). The EU standard clauses bind the parties who sign them, and Decision 2021/914 fixes their text. The ASEAN clauses are voluntary model terms. PDPC guidance, the Joint Guide, EDPB papers and the European Commission's questions and answers give a view: say whose. Say "the EU regulators' view" or "the EDPB". Where the answer depends on foreign law, identify the issue and advise taking local advice.
- For the AI subject, the PDPA, the Copyright Act 2021, the Fair Trading Act, the Parliamentary Elections Act and judgments bind ("must"). PDPC guidelines are "the PDPC's view" or "expects". IMDA's frameworks, chatbot guidelines and starter kits are voluntary: say "voluntary" in the answer. The courts' guide on generative AI is the courts' own guidance, enforced through costs and discipline. A ministerial answer explains policy and is never cited as law.
- For online safety, the Act (OSRAA), the Protection from Harassment Act (POHA) and the regulations bind ("must"). Ministry of Law and Online Safety Commission guidance and ministerial speeches explain them and are cited as such ("the Ministry of Law says"). Say when a provision is not yet in force. Refer to intimate image or child abuse material only by its legal category.
- For the incident subject, each regime keeps its own convention. The PDPA, the CII Regulations, the Banking Act and the Criminal Procedure Code say "must". MAS Notices say "must" for the class of institution named. MAS's circular, FAQ and Outsourcing Guidelines, the PDPC's guidelines and SGX's Practice Note say "should", "expects" or "the PDPC's view". SGX's Rules bind listed companies. The GDPR binds where it applies; the EDPB's guidelines are "the EU regulators' view", and the advice is to take local advice. Health Information Act incident duties and the Digital Infrastructure Act are described as not yet in force, or the facts are set after the start.
- For confidential information, the law is mostly judge-made. Name the court: "the Court of Appeal has held", "the Appellate Division", "the High Court", "a District Court". Cite the paragraph, e.g. "I-Admin [2020] SGCA 32 at [61]". Say "at an interim stage" for interlocutory decisions. "Must" is for statutes, contracts and duties the courts have settled. District Court decisions are recent illustrations, not settled law. Foreign cases are cited only through a Singapore judgment.
- For India, China and Malaysia, the statutes, rules, regulations and orders bind ("must"), and each India answer says what is in force. The Malaysian Commissioner's guidelines and the Chinese regulator's published answers are guidance: say whose view it is. The Chinese text of Chinese law prevails, and the English text of the Personal Information Protection Law is marked for reference only. Where the answer depends on local practice, identify the issue and advise taking local advice.
- For cybersecurity and computer misuse, the Cybersecurity Act, its regulations and the Computer Misuse Act bind ("must"). CSA's Code of Practice binds owners of critical information infrastructure through section 35A(6), and licence conditions bind licensees. The licensing office's FAQ and closing note, CSA's disclosure policy and GovTech's programme page are guidance: say "CSA's licensing office says". Razak [2026] SGDC 322 is a District Court decision on a guilty plea: name the court. Give legal categories only, never methods of attack or of avoiding detection.
- For scams, the Protection from Scams Act 2025, the Online Criminal Harms Act 2023 and the criminal statutes bind ("must"). The Shared Responsibility Framework and the E-Payments User Protection Guidelines are guidelines: say a bank or telco "is expected to" or "should". A code under the Online Criminal Harms Act has no legislative effect, but a designated provider given notice of it must take reasonably practicable steps to comply. Small Claims Tribunal and Assistant Registrar decisions do not bind other courts, and say so. Write for advisers and prevention; do not describe how a scam is run.
- For the EU AI Act, Regulation (EU) 2024/1689 as amended by Regulation (EU) 2026/1744 binds ("must"). Cite the consolidated text of 27 July 2026, and recitals as recitals. Commission guidelines, Q&A pages and codes of practice do not bind: say "the European Commission's view", "says" or "voluntary". Drafts are cited for nothing. High-risk rules start on 2 December 2027 (Annex III) or 2 August 2028 (Annex I products), so set the facts after the start or say when the duty begins. Identify the issue, and advise taking EU advice where the answer depends on it. Refer to intimate image or child abuse material only by its legal category.
- For copyright, the Copyright Act 2021, its regulations and judgments bind ("must"). Many leading judgments applied the Copyright Act 1987: say "under the earlier Act" where the wording has changed or the point is open. Give the date of the agreement whenever first ownership or the right to be named turns on 21 November 2021. Fair use is decided on all the circumstances: never say that a use is certain to be fair.
- For trade marks, the Trade Marks Act 1998, its rules, the Companies Act and judgments bind ("must", "has held"). IPOS decisions are decisions of a tribunal: write "the IPOS tribunal", never "the court". Foreign judgments are persuasive only and are not cited alone. The .sg dispute policy binds holders of .sg addresses by contract. Use invented brands; a real mark appears only in the name of a decided case.
- For patents, the Act, the Rules and judgments bind ('must', 'has held'). IPOS's Examination Guidelines, AI guidance and web pages say how IPOS sees the law ('IPOS says') and do not bind a court. The WIPO paper and the IPOS news page are used only for facts. Foreign cases are persuasive only.
- For IP licensing and open source, the Copyright Act 2021, Patents Act 1994, Trade Marks Act 1998, the other Acts cited and Singapore judgments bind ("must"). A licence text binds only as a licence: say "the AGPL requires" or "under section 13 of the AGPL", never "the law requires". Name the version of the licence. The Developer Certificate of Origin, contributor forms, GitHub's terms and project rules are practice or contract. The Open Source Initiative, the Free Software Foundation and the Apache Software Foundation give views: say whose. CCCS's guidelines are CCCS's view. Foreign decisions on open source licences are persuasive at most. Say "we found no Singapore decision" where that is the position.
- For cyber incidents and data breaches, the PDPA and its regulations, the Penal Code, the Criminal Procedure Code, the Terrorism (Suppression of Financing) Act, the CDSA, the Evidence Act, the Employment Act, the Companies Act and the Limitation Act bind ("must"). CSA's checklists and playbooks, MAS's guidelines and the PDPC's guides say what is advised or expected ("should"). The Counter Ransomware Initiative's guidance is not binding: say so. MDDI's replies state policy, never law. Say that Singapore has no general ban on ransom payments and that the Government strongly discourages them. Mention United States sanctions only as a reason to take United States advice. Keep the content defensive: never describe how an attack is carried out.

## One JSON file per topic: questions/<subject>/<nn>-<topic>.json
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

`{"from": "incident-clocks-01"}` in place of a question uses that question from another subject. Nothing else goes in that entry. The original is the only text.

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

Run `python3 tools/check.py <subject>` from the one-fact-apart folder. Everything it reports as ERROR must be fixed; read every WARN.
