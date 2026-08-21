# Compact Report: Document Types

The rest of this skill governs how a document looks. This file governs what goes in it.

Each type below gives a canonical section run: the order, the label, what belongs in the
section, and which pattern carries it. Follow the run unless the content argues otherwise.
Deviating is allowed and often right. Starting from nothing is not.

Section numbers are positional, not fixed to a label. If you drop section 04, renumber the
run so it stays sequential. `build.py check` reports gaps.

Patterns referenced below are defined in `template.html` and specified in
`design-tokens.md`: `table`, `ul.tight`, `kpis`, `tl` (timeline), `fig` (SVG diagram),
`lock`, `urgent`, `decision`, `def` (glossary), `seam`, `note.evidence`.

Two of those are easy to confuse. `lock` is gold and means settled. `urgent` is red and
means open. Never use `lock` for something that still needs a decision.

---

## Decision memo

The reader wants one thing: the call, and enough of the reasoning to challenge it. Put the
recommendation above the argument, never below it. Use `template.html`.

| # | Label | Contains | Pattern |
|---|---|---|---|
| 01 | Question | The decision stated as a question, with the deadline and who owns the call. | prose lead |
| 02 | Situation | What changed to force the decision now. Two or three facts, dated. | `ul.tight` |
| 03 | Constraints | Budget, headcount, contractual, or time limits that bound the answer. | `table` |
| 04 | Decision | Recommendation, options considered, reversibility, what would change it. | `decision` |
| 05 | Cost | What the recommendation costs, in money, time, and attention. | `kpis` |
| 06 | Risks | What goes wrong if the recommendation is right, and if it is wrong. | `table` |
| 07 | Sequence | What happens in what order once the call is made. | `tl` |
| 08 | Locked | Anything already decided that the memo is not reopening. Optional. | `lock` |
| 09 | Open | Questions the memo does not answer that still need an owner. Optional. | `urgent` |

The two failure modes: burying the recommendation under the analysis, and listing options
without saying which one you would pick. Both make the reader do the work you were asked
to do.

---

## Restructure proposal

The reader is being asked to accept disruption. The document has to make the current shape
legible before it proposes a new one. Use `template.html`.

| # | Label | Contains | Pattern |
|---|---|---|---|
| 01 | Premise | Why the current structure stopped working. One strong claim. | prose lead |
| 02 | Today | The current shape, stated without editorial. Roles, reporting, counts. | `table` |
| 03 | Symptoms | Observable evidence the structure is the problem, not the people. | `ul.tight` |
| 04 | Proposed | The new shape. Old values struck through, new values beside them. | `table` + `.strike` |
| 05 | Deltas | What moves, what merges, what ends. Counts, not adjectives. | `kpis` |
| 06 | Who is affected | Named roles and what changes for each. Do not aggregate people. | `table` |
| 07 | What this does not change | The reassurance section. Usually the most-read one. | `ul.tight` |
| 08 | Locked | Commitments held through the restructure. | `lock` |
| 09 | Sequence | Phasing, with the point of no return marked. | `tl` |

Section 07 is not optional padding. A restructure document that only lists change reads as
a threat, and readers stop evaluating it and start defending themselves.

---

## Pricing pivot

Numbers-dense by nature, which makes rule 6 the binding constraint: almost nothing belongs
in prose. Use `template.html`.

| # | Label | Contains | Pattern |
|---|---|---|---|
| 01 | Premise | What the current pricing is failing to do. | prose lead |
| 02 | Current | Today's tiers, prices, and mix. | `table` |
| 03 | Evidence | The data behind the claim that pricing is the problem. | `table` + `note.evidence` |
| 04 | Proposed | New tiers beside old, struck through, with deltas. | `table` + `.strike` |
| 05 | Impact | Revenue, margin, and churn projections at the new prices. | `kpis` |
| 06 | Migration | What happens to customers on the old prices. | `table` |
| 07 | Downside | The case where this loses money, stated seriously. | `ul.tight` |
| 08 | Locked | Prices, terms, or customers that are not moving. | `lock` |
| 09 | Sequence | Announcement, grandfather window, enforcement. | `tl` |

Section 07 done honestly is what makes the rest credible. A pivot document with no downside
section reads as a pitch.

---

## Status brief

Written to be read in 60 seconds by someone who has been away. Shortest of the types.
Use `template.html`, 5 to 7 sections.

| # | Label | Contains | Pattern |
|---|---|---|---|
| 01 | State | Where things stand in one sentence. Green, amber, or red, and why. | prose lead |
| 02 | Numbers | The three or four metrics that define the period. | `kpis` |
| 03 | Shipped | What actually landed since the last brief. | `ul.tight` |
| 04 | Slipped | What did not, with the new date and the reason. | `table` |
| 05 | Blocked | What needs a decision from the reader, with the deadline. | `urgent` |
| 06 | Next | The window ahead. | `tl` |

Section 05 is the point of the document. Everything else is context for it, which is why it
takes the urgent block rather than a plain card. If nothing is blocked, say so explicitly in
a plain card rather than dropping the section or leaving an empty urgent block.

---

## Roadmap scaffold

Wider time horizon, lower resolution, more likely to be wrong. Say so. Use `template.html`.

| # | Label | Contains | Pattern |
|---|---|---|---|
| 01 | Premise | What the roadmap is in service of. Not a list of features. | prose lead |
| 02 | Bets | The two or three things being wagered on, and why. | `ul.tight` |
| 03 | Sequence | Phased, by quarter or by window. | `tl` |
| 04 | Capacity | What can actually be built with the people who exist. | `kpis` |
| 05 | Dependencies | What has to be true elsewhere for this to hold. | `table` |
| 06 | Confidence | Which parts are firm and which are guesses. Label them. | `table` |
| 07 | Not doing | The explicit no-list. | `ul.tight` |
| 08 | Locked | Dates or commitments already made externally. | `lock` |

Section 06 is what stops a roadmap being read as a promise. Mark every row firm, likely, or
speculative, and put the speculative rows last.

---

## Standalone teaching scaffold

The second document scale. The reader meets the concept fresh and has only this document.
Use `template-teaching.html`, which carries this run already and enforces rule 10's four
extra requirements.

| # | Label | Contains | Pattern |
|---|---|---|---|
| 01 | Premise | The problem the reader already has. Not the model. | prose lead |
| 02 | The model | The model stated as its proponents would state it. | `ul.tight` |
| 03 | Provenance | Where it came from, who made it, how strong the evidence is. | `table` + `note.evidence` |
| 04 | Mechanism | How it works. A diagram belongs here if anywhere. | `fig` |
| 05 | Stages | Each stage, and its failure signature. | `table` |
| 06 | Worked example | One complete pass, start to finish. Mandatory. | `tl` |
| 07 | Failure modes | Where it breaks, what triggers it, what it costs. | `ul.tight` |
| 08 | Limits | What it does not claim. Who contests it. | `ul.tight` |
| -- | Seam | The line declaring the shift from general to specific. | `seam` |
| 09 | Application | The specific case. | `kpis` |
| 10 | First moves | What the reader does next week. | `tl` |
| 11 | Locked | Optional. | `lock` |
| 12 | Terms | Every piece of jargon used above. Mandatory, last. | `def` |

Sections 06 and 12 are the two that get dropped under time pressure and are the two that
make the difference between a document that teaches and one that summarises.

---

## Choosing a type

If the user's request does not name a type, infer it from what they are asking the document
to do:

| The document has to... | Type |
|---|---|
| get a yes or a no from a named person | Decision memo |
| make a case for changing who does what | Restructure proposal |
| justify moving prices | Pricing pivot |
| bring someone up to speed fast | Status brief |
| commit to a direction over quarters | Roadmap scaffold |
| teach a concept to someone who has never met it | Standalone teaching scaffold |

When two fit, pick the one whose section 01 you can write honestly. If you cannot write the
premise, the type is wrong.
