# One Fact Apart

A game for lawyers learning Singapore's Personal Data Protection Act 2012, Electronic Transactions Act 2010 or the Monetary Authority of Singapore's outsourcing rules for banks and other financial institutions, with the related regulations and official guidelines.

**[Play it now](https://vaibkoder.github.io/one-fact-apart/)**: 205 pairs on the PDPA, 109 on the ETA and 84 on MAS outsourcing.

![Two versions of a client situation, side by side, with the one fact that differs underlined](screenshots/question.png)

> **Important notice**
>
> **No legal advice.** This project is provided for general educational purposes only. It does not constitute legal advice, does not create a lawyer-client relationship, and must not be relied on as a substitute for advice from a qualified lawyer.
>
> **AI-generated and unreviewed.** The questions, answers, explanations and suggested advice were compiled by artificial intelligence. They have been subject to automated checks only, and have not been reviewed or verified by a qualified lawyer.
>
> **No assurance of accuracy.** The content may be inaccurate, incomplete or out of date. The law is stated as at the dates given below and will not necessarily be updated. Consult the primary sources and obtain professional advice before acting on any matter.
>
> **No affiliation.** This project is not affiliated with or endorsed by the Personal Data Protection Commission, the Infocomm Media Development Authority, the Monetary Authority of Singapore or any other public body.

You see two client situations that differ by one fact. Say whether your advice changes, then pick the reason. You get what to tell the client in each version, then a short note that puts the advice and the reason together, with links to the sources in line. Pairs you miss come back in later rounds.

Say why (shown in dark mode):

![Three possible reasons to choose from](screenshots/reason-dark.png)

Then see the answer:

![The answer, with what to tell the client in each version and a short note with its sources](screenshots/answer.png)

Each pair is worth two points: one for the call, one for the reason. Your score counts your latest attempt at each pair, so it goes up as you learn and down if you slip.

Play it online, or download this repository and open `index.html` in a browser. It works offline and needs nothing installed. Your score and progress stay in that browser. There is a dark mode, and you can drag the bar at the right edge to change the page width (double-click it to reset).

## What the answers are

- The law is as at 24 September 2026 (PDPA), 15 December 2026 (ETA) and 24 December 2026 (MAS outsourcing).
- MAS outsourcing covers Banking Act 1970 sections 47 and 47A, MAS Notices 658 and 1121, and both sets of Guidelines on Outsourcing. In 2026 MAS consulted on new Third-Party Risk Management Guidelines to replace the Guidelines. The questions do not cover that proposal.
- The suggested advice is cautious and the facts are simplified. Where a point is open, the answer says so.

## Changing the questions

Questions are in `questions/pdpa/`, `questions/eta/` and `questions/outsourcing/`, one file for each topic. `RULES.md` explains how they are written. Each question carries the passages that support it, which were matched by an automated check against stored sources and research notes and are left out of the game page.

After an edit, check and rebuild (Python 3, nothing to install):

    python3 tools/check.py pdpa
    python3 tools/check.py eta
    python3 tools/check.py outsourcing
    python3 tools/build.py

The research packs behind the questions are not included here. Without them the checker tests the format and the writing rules, but not the links or supporting passages.

Once people are playing, add new questions with new ids and do not renumber old ones, because saved progress is kept by id.

To correct an answer while playing, choose "Something wrong with this one?" and write a note. The first page then offers all your flagged questions to copy.

## Licence

MIT; see `LICENSE`. It covers the game and the questions. It does not cover the short quotations from statutes, guidelines, judgments and other official sources in the question files, which belong to their publishers.
