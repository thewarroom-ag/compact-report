---
name: compact-report
author: Shadow, CEO of The War Room
version: 3.1.0
description: |
  Render compact, dense single-page HTML strategic documents in a working-doc aesthetic:
  Geist embedded as base64, white paper with a cream summary well, ink palette with
  deep-red and gold accents. Built for internal scaffolds, planning docs, restructure
  proposals, pricing pivots, decision memos, status briefs, and any dense one-pager that
  needs structure without the editorial weight of a long-form brief or the formal weight of
  a branded PDF.

  Triggers on 'scaffold this', 'compact plan', 'one-pager', 'working doc', 'put this in a
  scaffold', 'restructure doc', 'planning doc', 'decision memo', 'dense brief', 'strategic
  scaffold', 'codify this in a scaffold', or any request to convert a strategic
  conversation into a dense HTML artifact for review. Also triggers when the prior turn
  produced a plan in chat and the next move is to format it.

  Do not use it for formal brand-templated PDFs, for editorial long-form with charts, or
  for anything whose primary deliverable is print.
license: See README.md. The bundled typeface is third-party and is not covered by any
  license granted on this skill.
---

# Compact Report Skill

Render strategic plans, pivots, scaffolds, and decision memos as self-contained dense HTML one-pagers. Output is a single HTML file with the typeface embedded as base64, no network dependency, openable anywhere. Designed for working documents that get pressure-tested before they become formal deliverables.

Authored by Shadow, CEO of The War Room.

## When to use this skill

- A strategic plan, pivot, or restructure proposal has been worked out in chat and the next move is to put it into a reviewable artifact.
- The user says any of: 'scaffold this', 'put this in a doc', 'compact plan', 'one-pager', 'working doc', 'decision memo', 'codify this'.
- A dense single-page format is more useful than a multi-page PDF (early-stage thinking, internal review, pre-formal documents).
- The audience is the user themselves or a small internal trust circle, not external stakeholders.

Do NOT use this skill for:
- Formal brand-templated deliverables. If the user has a house brand skill, that one owns the output.
- Editorial long-form analysis with charts and figures as the main event.
- Public-facing or customer-facing materials. Those need full brand treatment.
- Multi-page documents that span more than what fits comfortably on one screen plus minimal scroll.
- Anything whose primary deliverable is a printed page or a PDF. Print works here, but it is the secondary path.

## Critical rules

1. **Compactness is the point, at two scales.** Body font sits at 12.5-13px. Tables and KPI labels go smaller (9-11px). Padding is tight (10-14px on sections, 24px on body). Prefer two-column grids, not single-column flow. Two document scales exist:
   - **Working scaffold** (internal iteration): one viewport on a 1440px desktop, 8-10 sections. The default. Use `references/template.html`.
   - **Standalone teaching scaffold** (reader meets the concept fresh): 10-14 sections, up to 3-4 A4 pages in print. Density rules still apply per section. The extra length buys exposition, a worked example, and a glossary, never padding. Use `references/template-teaching.html`, which carries the required sections already.

   Declare the scale on the `<html>` element with `data-scale="working"` or `data-scale="teaching"`. `build.py check` reads it and enforces the extra teaching requirements.

2. **The output is one self-contained file.** Never reference a font or a stylesheet by URL or filesystem path. The HTML must render on a machine with no network and none of these files installed. Both templates carry two build placeholders, one for the fonts and one for the stylesheet; `scripts/build.py inject` fills them from `assets/fonts/fonts-base64.css` and `assets/report.css`. Edit the stylesheet in `assets/report.css`, never inside a template, and never in a built document. The font stack falls back to the system sans, so even a stripped document renders correctly, just not in the house face.

3. **Section numbering is mandatory.** Every section card carries a two-digit number (01, 02, 03...) in the right of its header. Numbers establish ordering and let the user reference sections in conversation ("update 04", "kill 07"). The numbers are visual anchors, not chapter markers. Keep them sequential with no gaps; `build.py check` flags duplicates and breaks in the run.

4. **One accent color, one highlight color.** Every color comes from a token, never a hex literal, including inside SVG diagrams. That is what lets the document carry a theme.

   Deep red (`#8b1a1a`) for the primary accent (section numbers, timeline labels, strike-throughs, key deltas). Warm gold (`#b88a3e`) for structure (KPI rules, list bullets) and the lock block. No top rule above the header; the black header rule carries the top edge. No other colors. Green allowed only for positive deltas in tables. Red allowed only for negative deltas. Small gold text uses `#6F5320` for contrast.

5. **Two emphasis blocks, and they mean opposite things.** Gold is settled. Red is open. Getting this backwards is the most common mistake with this format, because both blocks are visually loud and it is tempting to reach for whichever one is nearer.
   - **Lock block** (`.lock`, gold tint, solid gold border): items that are non-negotiable, off-limits, or **already decided**. It exists so a reader stops relitigating settled questions. Never solid gold fill: it reads too loud on screen and floods toner in print.
   - **Urgent block** (`.urgent`, accent-red tint, solid red border): the one **open** thing the document exists to extract, usually a decision. It carries an `.ask` strip naming the owner, the date it is needed by, and what happens if it slips. An urgent item without a named owner and a date is a complaint, not a request.
   - Maximum one of each per document. If two things are urgent, neither is. Skip either block entirely when there is nothing genuinely locked or nothing genuinely blocked.
   - Never put an unresolved item in the lock block. `build.py check` flags a lock block whose text reads as open, but it cannot catch every phrasing, so the judgment is yours.

6. **Numbers belong in tables and KPI tiles, not prose.** If a paragraph contains more than two numbers, restructure into a table. Tabular numerics are easier to scan and update.

7. **No icons.** This is a working doc. Typography first. No decorative icons or illustration. Concept diagrams are the one exception, governed by rule 9.

8. **Mobile cascade is automatic.** The template includes `@media (max-width: 768px)` and `@media (max-width: 480px)` blocks that collapse two-column grids to single column, drop KPI rows from four-up to two-up, stack the header and footer, and tighten body padding. The doc must remain dense and legible on phones without losing its working-scaffold character. When adding custom layout (wide tables, full-width SVGs, special grids), include a per-doc media query override rather than rewriting the cascade.

9. **SVG concept diagrams are allowed, icons are not.** When a concept is a cycle, a curve, a flow, or a spatial relation that a table or list cannot carry, draw it as an inline SVG. Rules:
   - Maximum 2 diagrams per document. Each must earn its place. If a table says it, use the table.
   - Inline SVG only, with a viewBox and `width:100%`. No external images, no base64 raster.
   - Colors come from the tokens with `var()`, never from hex literals: `var(--ink)` for forms, `var(--gold)` for structure, `var(--gold-deep)` for small gold text, `var(--muted)` for secondary labels, `var(--accent)` for warnings and exit markers. Gold fills at low opacity (0.10-0.16) for bands and zones. A diagram written in hex will not follow the theme and will be unreadable in dark. If the doc carries a house brand's tokens, the diagrams use that brand's palette instead, same roles.
   - Sans type only inside diagrams, minimum 10px labels, 11px for anything that must survive print.
   - Stroke weights 1.5px minimum so lines hold on a laser printer. Wrap each figure in `.fig` with `break-inside:avoid` for print.
   - Every diagram gets a numbered caption line (`Fig. 1 / ...`) in condensed small caps.
   - Rule 7 still stands: no decorative icons, no illustration. Diagrams explain, they never decorate.

10. **Standalone context is mandatory.** Assume the reader meets the concept for the first time and has only this document. Before arguing against a model, state the model. Open every section with a 2-4 sentence prose lead that says why the section exists. Name people with first and last name on first mention so the reader can look them up. Close the document with a short Terms section that defines every piece of jargon used. If a term needs no definition, it should not have been jargon. Four further requirements for the standalone scale:
   - **One worked example.** Show one complete pass through the model, start to finish, in a single section. A reader who knows the stages but has never seen a full run does not know the model.
   - **Declare audience shifts.** If the document moves from general instruction to a specific application, say so in one line at the seam. Never let a general doc quietly become a personal one.
   - **Evidence status notes.** When a named study carries a load-bearing number, add one honest line on how strong it is and where it came from. A reader who checks a citation and finds it softer than presented distrusts the whole document.
   - **No undefined terms anywhere.** Including inside the lock block. If a term appears only once and needs the glossary, point to it ("See Terms").

## Structural patterns

### Header
Two-line header: working title on the left in bold, version + date + audience metadata on the right in small caps. Black bottom rule.

### Summary block
Single paragraph in a subtle cream-tinted block with a left red rule. Sets the premise in 2-3 sentences. Lead with one strong claim.

### Section grid
Two-column grid of section cards. Each card:
- Section number (right) and label (left) in small caps as the header
- One-line H3 statement of the section's claim
- Either a tight table, a `ul.tight` list, or a KPI row
- Optional `.note` line for caveats

A section can span both columns by adding `.full` class.

### KPI tiles
2-4 tiles in a row inside a section. Each tile: tiny label in small caps, large bold number. Gold left rule. Use for targets, baselines, deltas.

### Decision block
For decision memos. Full-width. Carries the four things a generic card grid cannot: the recommendation stated once and stated first, the options considered with the case for and against each, how costly the decision is to undo, and what would change it. Maximum one per document. A memo that makes the reader infer the recommendation has failed.

### Urgent block
Accent-red-tinted block with a solid red border, full width. The counterpart to the lock block: gold is settled, red is open and waiting on somebody. Carries the ask stated so it can be answered yes or no, the options with what each costs, and an `.ask` strip of owner, date needed, and consequence of slipping. Maximum one per document. This is the block a status brief or an escalation is built around.

### Locked block
Gold-tinted block with a solid gold border. Bullet list of items that are off-limits or already decided. Maximum one per document. Never for anything unresolved; that is what the urgent block is for.

### Seam
A single full-width line, ruled above, declaring that the document is about to stop being general and start being specific. Required by rule 10 wherever that shift happens. One line, no card.

### Tables
Tight rows (4-6px padding). Numeric columns right-aligned with `td.num-c`. Tabular-numeric font feature on. Struck-through old values use `.strike` class. Deltas use `.delta-up` / `.delta-down` for green/red.

### Timeline
Two-column grid: when (left, red small-caps), what (right with left rule). Used for phased rollout, Q1/Q2/Q3 plans.

### Footer
Single line in small muted type: title and version, author, scale and audience.

### Theme
Default is light. Set `data-theme="dark"` on the `<html>` element for a dark ground, or `data-theme="auto"` to follow the reader's system setting. Dark is opt-in per document and always prints light. Choose it when the document will be read on a phone at night more often than it will be printed.

### Reading size
`--scale` on `:root` multiplies every type size without touching the layout. `1` is the default, `1.15` is comfortable, `1.3` is presentation size. Use it rather than loosening the density rules for one reader.

### Optional: hero illustration (rare, deliberate)

The default compact-report is pure typography. Rule 7 (no icons) holds for the working-doc register: when a doc is read in 90 seconds and iterated weekly, iconography slows scanning and dates fast.

A *single full-width hero illustration* is allowed only when the document's central concept is genuinely a **scene** that a table, list, or chart cannot carry, and the doc is being shared beyond the immediate trust circle (for example a working scaffold about to be promoted to a stakeholder review). This is rare. The default remains zero illustrations.

When a hero illustration is justified, generate it with whatever image model the environment already has available. There is no required provider and this skill bundles no image tooling; if no image generation is available, skip the illustration rather than substituting stock art. Prompt for 2D vector output in the document palette:

```
2D vector illustration, flat color planes, working-document register.
Palette: cream paper #FAF7F0 background, deep ink #1A1612 for primary
forms, deep red #8b1a1a for the single accent, warm gold #b88a3e for
emphasis only, muted brown-grays for secondary forms. No gradients,
no photorealism, no 3D, no shading beyond flat planes. Single scene,
centered, clean geometric edges. Restrained, internal-document feel.

SCENE: [2-3 sentences naming the central object and composition,
grounded in the doc's content. No abstract nouns.]
```

Placement: directly beneath the summary block, above the first section card. Width: full article width. Maximum one per document. Embed as base64-encoded PNG inside an `<img>` tag to preserve the self-contained-HTML requirement. Note that a base64 PNG will dominate the file size; `build.py check` warns past 900 KB.

If the illustration is added and the doc gets re-scoped back to an internal scaffold, cut the illustration on the next revision. It is a bridging move for promotion-to-formal, not a permanent fixture of the working doc.

## Bundled assets

Everything needed to build is inside this skill folder. Nothing is fetched from the network.

- `assets/report.css`: the stylesheet, and the single source of truth for it. Edit here. Never edit CSS inside a template or inside a built document.
- `assets/fonts/Geist-{Regular,Medium,Bold}.woff2`: the three weights, 400/500/700. Geist, SIL Open Font License 1.1, licence text in `assets/fonts/OFL.txt`.
- `assets/fonts/fonts-base64.css`: the same three weights pre-encoded as `@font-face` blocks.
- `references/template.html`: the working-scaffold skeleton. Every pattern in one file: header, summary, card variants, KPI tiles, diagram figure, decision block, lock block, timeline, glossary, footer.
- `references/template-teaching.html`: the standalone-teaching skeleton, with the worked example, seam, evidence note, and glossary sections pre-slotted.
- `references/document-types.md`: canonical section runs for six document types, and a table for picking between them. Read this before deciding what goes in the document.
- `references/design-tokens.md`: the full design system (palette, type scale, layout, themes, the two document scales, diagram rules).
- `examples/`: four finished documents, shipped as source with the build placeholders unfilled. A decision memo, a restructure proposal, a status brief, and a teaching scaffold. Read the one matching the type you are about to write; they carry more about the register than the rules do. To view one, `inject` it to a temporary file.
- `scripts/build.py`: three commands. `inject` fills the font and stylesheet placeholders. `check` preflights a finished doc against rules 3, 5, 6, 9, and 10. `pdf` renders through WeasyPrint with grid-to-block overrides (WeasyPrint crashes on CSS grid) and takes an optional `a4` or `letter` argument. For a pixel-exact two-column PDF, print the HTML from Chrome instead; the embedded print stylesheet handles both paper sizes.
- `README.md`: install instructions and the typeface licensing note. Read it before redistributing this skill.
- `CHANGELOG.md`: what changed between versions.

## Build workflow

1. Pick the document type from `references/document-types.md` and read its section run. If the request does not name a type, use the table at the end of that file to infer one.
2. Read the matching example in `examples/` if one exists. It carries the register.
3. Copy `references/template.html` (working scaffold) or `references/template-teaching.html` (teaching scaffold). Replace the placeholder content with real sections following the run. Fill or delete every `{{PLACEHOLDER}}`, including `{{AUTHOR}}` in the footer.
4. Run `python3 scripts/build.py inject draft.html out.html`.
5. Run `python3 scripts/build.py check out.html` and clear everything it reports as FAIL. Read the notes too; they are rule violations that are sometimes justified, and you should be able to say why when you leave one standing.
6. Write the output to the environment's normal output location and present it. If the environment has a designated outputs directory, use it; otherwise write next to the working files and give the user the path.
7. For PDF: `python3 scripts/build.py pdf out.html out.pdf letter`, noting the single-column trade-off, or Chrome print for two-column.

The user can iterate on the doc by referencing section numbers ("update 04", "add a 09 for timeline", "kill the lock block"). Renumber the run when a section is inserted or removed so the numbering stays sequential; `check` fails on a gap.

See `references/design-tokens.md` for the full design system and `references/document-types.md` for what goes in each section.

## File output naming

Use a clear context prefix, then the subject, then the doc type:

- `Acme_Restructure_Scaffold.html`
- `Acme_Q3_Pricing_Pivot.html`
- `Acme_Personnel_Decision_Memo.html`
- `ProjectName_Roadmap_Scaffold.html`

Substitute the user's own org or project shorthand for the prefix. Version in the doc header, not the filename. Filename stays stable across iterations so the user can replace in-place when sharing.

## Versioning

Header shows a version stamp: `v0.1`, `v0.2`, etc. Bump on substantive content changes. Keep the same filename so iterations replace cleanly. The footer can also note revision context, for example "pre-review", "post-board", or a named gate the document is heading into.

## Casework handoff

If a `CASE.md` file exists in the working directory or a parent, append a handoff note to it when you finish:

```
## Handoff: render, <YYYY-MM-DD>
Answered: <the question this stage actually settled>
Still open: <what it could not settle>
Next: <tool>, because <reason>
Artifact: <path, relative to the case folder>
Would change this: <the fact that would overturn the answer>
```

All six lines are always present. Write `none` where one does not apply, because a missing line reads as an oversight and `none` reads as an answer. When the work is finished, write `Next: nothing, the work is finished`, which is the common case.

The artifact from this skill is the built HTML document itself, so name the file you wrote and not the draft it came from.

If there is no `CASE.md`, behave exactly as you do now. The format is defined by [Casework](https://github.com/thewarroom-ag/casework).
