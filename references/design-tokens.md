# Compact Report: Design Tokens

## Color

| Token | Value | Use |
|---|---|---|
| --paper | #FFFFFF | Page background. White, not cream, so print stays clean. |
| --well | #FAF7F0 | Summary block tint. The only cream surface. |
| --ink | #000000 | Headlines, table keys, strong text. |
| --body | #1A1A1A | Body text. |
| --muted | #5A5A5A | Notes, labels, secondary text. |
| --faint | #717171 | Metadata, captions, table headers. Darkened from #7A7A7A in 2.0.0; the old value failed WCAG AA on the smallest text. |
| --rule | #D8D5CF | Card borders, section rules. |
| --hair | #EBE8E2 | Row separators inside tables and lists. |
| --accent | #8b1a1a | Deep red. Section numbers, timeline labels, warning text in diagrams, negative deltas. |
| --gold | #b88a3e | Warm gold. KPI left rules, list bullets, lock block border and tint. |
| --gold-deep | #6F5320 | Darkened gold for small text. Raw gold on white fails contrast below 14px. |
| --positive | #1B7F3B | Positive deltas in tables only. |
| --lead | #2E2E2E | Prose leads. Slightly lifted off body so a lead reads as introduction. |

Rules: two accents maximum on any element. The lock block is a gold tint with a
solid gold border, never solid gold fill (solid gold reads too loud on screen and
floods toner in print). Small gold text always uses --gold-deep. Every color in a
document, including inside SVG diagrams, comes from a token with var(). A hex
literal anywhere is a bug: it will not follow the theme.

## Themes

Default is light and needs no attribute. Two opt-ins, both set on `<html>`:

| Attribute | Behaviour |
|---|---|
| (none) | Light. The default, unchanged from 1.x. |
| data-theme="dark" | Dark ground, lifted accent, inverted gold-deep. |
| data-theme="auto" | Follows the reader's system setting. |

The dark palette is a full token set, not an inversion. Two roles change meaning:
--gold-deep lightens rather than darkens (its job is legible small gold text,
which on black means going up), and --accent lifts from #8b1a1a to #E0736A,
because the original red does not clear contrast on a dark ground. Every dark
value was checked against WCAG AA for the smallest text that uses it.

Dark always prints light. The print stylesheet forces the light token set
regardless of data-theme, because nobody prints a black page.

## Reading size

--scale on :root multiplies every type size. Layout is untouched, so the document
does not overflow the viewport at larger sizes; density tightens slightly instead.

| Value | Use |
|---|---|
| 1 | Default. |
| 1.15 | Comfortable. Long reading, or a reader who asks. |
| 1.3 | Presentation. Reading off a screen across a room. |

Print sizes are in pt and are deliberately outside the multiplier, so a document
prints the same whatever it was read at.

## Type

One family: Geist, embedded as base64 (assets/fonts/fonts-base64.css).
No serif anywhere, at any size. Mono falls back to the system stack for
metadata, section numbers, and footers. The stack degrades to the system sans
if the base64 block is ever stripped, so a document never renders in a serif
by accident.

| Element | Size | Weight |
|---|---|---|
| H1 | 22px | 700 |
| Section h3 | 12.5px | 700 |
| Body / prose lead | 12.5 / 11.5px | 400 |
| Tables | 11.5px | 400, keys 700 |
| Notes / captions | 9.5 / 8.5px | 400 |
| Labels (small caps) | 9px | 500-600, letter-spacing .1-.15em |
| KPI value | 20px | 700 |

## Layout

Two-column grid, 12px gap, cards at 11-13px padding. `.full` spans both
columns. Body max-width 1180px, 24px page padding. Mobile cascade collapses
to one column at 768px, tightens at 480px. Print stylesheet is embedded:
@page size auto so the same file prints on A4 and US Letter, 11mm margins,
cards never break across pages.

## Two document scales

Declared on `<html>` with data-scale, which `build.py check` reads.

- **Working scaffold** (`data-scale="working"`): one viewport, 8-10 sections.
  Internal iteration. Skeleton: references/template.html.
- **Standalone teaching scaffold** (`data-scale="teaching"`): 10-14 sections, up
  to 3-4 A4 pages. Requires: prose lead per section, one worked example, a
  declared seam at any audience shift, evidence status notes, glossary at the end.
  Skeleton: references/template-teaching.html.

Section runs for both, and for four more document types, are in
references/document-types.md.

## Blocks

Three blocks are capped at one per document, because a second one means the
document is doing two jobs:

| Block | Ground | Purpose |
|---|---|---|
| .lock | gold tint | Items decided, off-limits, or protected. Settled. |
| .urgent | accent tint | The one open item the document exists to extract. Not settled. |
| .decision | well + accent rule | Recommendation, options, reversibility, what would change it. |
| .seam | ruled line | Declares a shift from general instruction to a specific case. |

Gold and red are not interchangeable here. Gold says stop arguing about this, red
says somebody has to answer this. A document that gets them the wrong way round
reads as calm about the thing that is on fire. The urgent block's tint is accent
red at 9 percent over the surface, which clears WCAG AA for every text role that
sits on it in both themes.

## SVG concept diagrams

Maximum 2 per document. Inline SVG with viewBox, width 100%. Colors come from
the tokens with var(), never hex: var(--ink) forms, var(--gold) structure,
var(--accent) for warnings and exit markers only. Sans type inside diagrams, 10px minimum,
11px for anything that must survive print. Strokes 1.5px minimum. Every
figure gets a numbered small-caps caption. Diagrams explain cycles, curves,
flows, and spatial relations. They never decorate.
