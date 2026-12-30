# One Fact Apart

A game for lawyers learning Singapore's data, technology, intellectual property and financial-sector technology rules, with the related regulations and official guidelines.

**[Play it now](https://vaibkoder.github.io/one-fact-apart/)**: 1478 different pairs in twenty-one subjects.

![Two versions of a client situation, side by side, with the one fact that differs highlighted](screenshots/question.png)

> **Important notice**
>
> **No legal advice.** This project is provided for general educational purposes only. It does not constitute legal advice, does not create a lawyer-client relationship, and must not be relied on as a substitute for advice from a qualified lawyer.
>
> **AI-generated and unreviewed.** The questions, answers, explanations and suggested advice were compiled by artificial intelligence. They have been subject to automated checks only, and have not been reviewed or verified by a qualified lawyer.
>
> **No assurance of accuracy.** The content may be inaccurate, incomplete or out of date. The law is stated as at the dates given below and will not necessarily be updated. Consult the primary sources and obtain professional advice before acting on any matter.
>
> **No affiliation.** This project is not affiliated with or endorsed by the Personal Data Protection Commission, the Infocomm Media Development Authority, the Monetary Authority of Singapore, the Ministry of Health, the Online Safety Commission, the Cyber Security Agency of Singapore, the Intellectual Property Office of Singapore, the Singapore Police Force or any other public body.

You see two client situations that differ by one fact. Say whether your advice changes, then pick the reason. You get what to tell the client in each version, then a short note that puts the advice and the reason together, with links to the sources in line. Questions you miss come back in later rounds.

Say why (shown in dark mode):

![Three possible reasons to choose from](screenshots/reason-dark.png)

Then see the answer:

![The answer: the reason picked, the right reason, what to tell the client in each version and a short note with its sources](screenshots/answer.png)

There is one count: the questions you have right. A question is right when your latest attempt got both the call and the reason. Miss either and it goes on the list to revisit. Green marks what is right and red what is wrong, always with a tick or a cross.

Play it online, or download this repository and open `index.html` in a browser. It works offline and needs nothing installed. Your progress stays in that browser. There is a dark mode, and you can drag the bar at the right edge to change the page width (double-click it to reset).

## What the answers are

| Subject | Pairs | Law as at | Covers |
|---|---|---|---|
| Personal Data Protection Act | 257 | 24 September 2026; NRIC, security, enforcement and claims topics 29 December 2026 | The Act, its regulations and the PDPC's guidelines, NRIC numbers, and how the PDPC and the courts have applied the Act |
| Cross-border transfer tools | 52 | 29 December 2026 | ASEAN model clauses, Global CBPR certificates, the reach of the GDPR, the EU standard clauses and the UK's separate documents |
| Privacy law in India, China and Malaysia | 59 | 29 December 2026 | When the three laws reach a company with its headquarters in Singapore, and what they require. **Most of India's Act starts around 13 May 2027** |
| Health Information Act | 57 | 29 December 2026 | The Health Information Act 2026, which **starts in stages from 4 January 2027**, and how it fits with the PDPA and healthcare licensing rules |
| MAS outsourcing rules | 84 | 24 December 2026 | Banking Act 1970 sections 47 and 47A, MAS Notices 658 and 1121, and both sets of Guidelines on Outsourcing |
| MAS technology risk rules | 62 | 29 December 2026 | The Notices on Technology Risk Management and Cyber Hygiene, and the technology risk and business continuity guidelines |
| MAS AI risk guidelines | 46 | 29 December 2026 | MAS's October 2026 guidelines, which **take effect in stages from 7 October 2027** |
| Scam losses and prevention | 47 | 29 December 2026 | The Shared Responsibility Framework, the E-Payments User Protection Guidelines, the Protection from Scams Act 2025, the Online Criminal Harms Act 2023 and claims to recover money |
| Cyber incidents and data breaches | 339, of which 59 are only here | 29 December 2026 | One incident from start to finish: security, vendors and plans, the first hours, evidence and privilege, ransom demands, who must be told and when, public statements, PDPC investigations and claims. The other 280 pairs come from twelve other subjects |
| One incident, many reports | 51 | 29 December 2026 | One data or cyber incident across the PDPA, MAS, the Cybersecurity Act, health rules, the GDPR, SGX, insurers, contracts and the police: which deadline starts first and who reports |
| Cybersecurity and computer misuse | 54 | 29 December 2026 | The Cybersecurity Act 2018 and the Computer Misuse Act 1993: critical systems, CSA's powers, licensing, security testing and authority to access a system |
| Digital Infrastructure Act | 98 | 29 December 2026 | The Digital Infrastructure Act 2026, **passed but not yet in force**, with the parts of the Cybersecurity Act 2018 that meet it and IMDA's voluntary guidelines |
| Online safety and doxxing (OSRAA) | 54 | 29 December 2026 | The Online Safety (Relief and Accountability) Act 2025, of which **only five of thirteen harms had started**, with the harassment, broadcasting and data protection laws it meets |
| Electronic Transactions Act | 109 | 15 December 2026 | Electronic signatures and records, deeds, powers of attorney, company and land documents |
| AI rules | 52 | 29 December 2026 | Building and using AI outside finance: which documents bind, personal data, copyright, agents, contracts and court documents |
| EU AI Act for Singapore companies | 46 | 29 December 2026 | When the EU's AI Act reaches a Singapore company, its role, banned practices, high-risk systems, transparency and fines. **High-risk rules start on 2 December 2027 and 2 August 2028** |
| Copyright for businesses | 55 | 29 December 2026 | What is protected, who owns work by staff and freelancers, using other people's work, software, platforms and remedies under the Copyright Act 2021 |
| Trade marks and passing off | 55 | 29 December 2026 | The Trade Marks Act 1998, passing off, company names and .sg addresses |
| Patents | 53 | 29 December 2026 | Keeping an invention new, ownership, filing abroad, buying and licensing, infringement and validity under the Patents Act 1994 |
| IP licensing and open source | 74 | 29 December 2026 | Moving a project from one open source licence to another, such as AGPL to MIT with many contributors; using open source in products; and commercial licences |
| Confidential information | 54 | 29 December 2026 | What is confidential, who must prove what after *I-Admin* [2020] SGCA 32, departing employees, confidentiality agreements, accidental receipt and remedies |

- A question used in two subjects counts once. Answer it in either place and it counts in both.
- Some of this law has not started. The first page of each subject says what is in force, and what is about to change, on its date.
- Proposals under consultation are not covered, except to warn that a change may be coming.
- PDPC decisions show how the regulator applies the Act. They do not bind the courts.
- The subjects on cross-border transfers, on India, China and Malaysia, and on the EU AI Act cover foreign law only far enough to spot the issue. Where the answer turns on it, the advice is to ask a local lawyer.
- We found no Singapore decision on an open source licence, and those questions say so where it matters.
- We found no Singapore decision on whether a forensic report made after a cyber attack is privileged when no claim is in sight, or on whether money meant for a ransom must be reported as a suspicious transaction. Those questions say so.
- The online safety subject mentions the image-based harms only by legal category, and does not test image-based child abuse.
- The suggested advice is cautious and the facts are simplified. Where a point is open, the answer says so.

## Changing the questions

Questions are in `questions/`, with a folder for each subject and a file for each topic. `about.json` in each folder holds the subject's name, group, date and any change ahead. `RULES.md` explains how they are written. Each question carries the passages that support it, which were matched by an automated check against stored sources and research notes and are left out of the game page.

After an edit, check the subject by its folder name and rebuild (Python 3, nothing to install):

    python3 tools/check.py pdpa
    python3 tools/build.py

The research packs behind the questions are not included here. Without them the checker tests the format and the writing rules, but not the links or supporting passages.

A question used in a second subject is listed there as `{"from": "its-id"}`. Edit it in its own subject, and do not rename or delete it.

Once people are playing, add new questions with new ids and do not renumber old ones, because saved progress is kept by id.

To correct an answer while playing, choose "Something wrong with this one?" and write a note. The first page then offers all your flagged questions to copy.

## Licence

MIT; see `LICENSE`. It covers the game and the questions. It does not cover the short quotations from statutes, guidelines, judgments and other official sources in the question files, which belong to their publishers.
