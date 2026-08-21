# Changelog

Versions follow semver. Major bumps mean a document built against an older version
may need edits to keep passing `build.py check`.

## 3.1.0

### Added

- A Casework handoff block at the end of `SKILL.md`. If a `CASE.md` file sits in the
  working directory or a parent, a finished render now appends a six-line note to it:
  what the render settled, what it could not settle, which tool comes next and why,
  where the built document is, and the fact that would overturn the answer. All six
  lines are always written, with `none` where a line does not apply, because a missing
  line reads as an oversight. Five skills covered one pipeline and none of them knew
  the others existed, so work could not travel between them without a person retyping
  the context into the next tool. The format belongs to Casework. With no `CASE.md`
  present, a render behaves exactly as it did before.
- `author` in the `SKILL.md` frontmatter.

### Changed

- The frontmatter `version` field tracks `VERSION.md` at 3.1.0. Nothing about the
  format changed: same tokens, same rules, same sizes, and every document built under
  3.0.0 still passes `build.py check`.

## 3.0.0

Replaces the bundled typeface. Every document built with this version renders in a
different face than one built with 2.x, which is why this is a major bump rather than a
minor one. Nothing else about the format changed: same tokens, same rules, same sizes.

### Changed

- The typeface is now **Geist**, (c) 2023 Vercel in collaboration with basement.studio,
  under the SIL Open Font License 1.1. Files are unmodified, name tables intact, and the
  full licence text ships at `assets/fonts/OFL.txt`.
- The CSS family is now `Geist`. Previous versions used a `War Room Sans` alias over a
  font that was not ours to alias. Geist declares no Reserved Font Name, so no alias is
  needed and none is used.
- `LICENSE` and the README typeface section rewritten. Both previously carried a warning
  that the bundled font was third-party proprietary and blocked redistribution. That
  warning is gone because the condition it described is gone.
- Font payload is larger and better: 975 glyphs and 728 codepoints, against 684 glyphs
  before, so accented and extended Latin now render rather than falling back.

### Removed

- The three `WarRoomSans-Text-*.woff2` files. They were Anthropic Sans Text, renamed at
  the filename level only, and were never redistributable.

## 2.2.0

### Added

- `examples/Northgate_Platform_Migration_Status_Brief.html`: a status brief, the fourth
  worked example and the type that has none until now. It is the document whose writing
  exposed the missing urgent block in 2.0.0, rebuilt the way the rules now prescribe.
  It deliberately carries no lock block: nothing in a status brief is settled, so gold
  would be the wrong signal on every item in it.

## 2.1.0

Adds the urgent block. Found by testing 2.0.0 end to end: writing a status brief against
the shipped instructions, the only visually prominent block available was `.lock`, so the
"Blocked" section went in it. Gold means settled. An open blocker is the opposite. The
format had no way to say "this is the thing that needs an answer", so it borrowed the way
to say "this is decided", and `check` passed it because the problem is semantic.

### Added

- Urgent block (`.urgent`): accent-red tint, solid red border, full width. The counterpart
  to the lock block. Carries the one open item the document exists to extract.
- Ask strip (`.ask`): owner, date needed by, and consequence of slipping. Required inside
  an urgent block. An urgent item without an owner and a date is a complaint.
- `check` now enforces one urgent block per document, requires the ask strip inside it,
  and warns when a lock block's text reads as unresolved (blocked, waiting on, needs a
  decision, open question, TBD, and similar).

### Changed

- Rule 5 rewritten. It used to describe one block; it now describes the pair and states
  the distinction explicitly, because getting it backwards is the easy mistake.
- Status brief section 05 in `document-types.md` now specifies `urgent` rather than a
  plain list, and decision memos gained an optional section 09 for open questions.
- `references/template.html` carries the urgent pattern, placed directly above the lock
  block so the contrast between them is visible when reading the template.

## 2.0.0

First release packaged for distribution. Authored by Shadow, CEO of The War Room.

### Added

- `README.md` with install instructions and the typeface notice.
- `references/document-types.md`: canonical section runs for six document types
  (decision memo, restructure proposal, pricing pivot, status brief, roadmap
  scaffold, standalone teaching scaffold), plus a table for choosing between them.
- `references/template-teaching.html`: a skeleton for the standalone teaching scale,
  with the worked example, seam, evidence note, and glossary sections pre-slotted.
- `examples/`: three finished documents. A decision memo, a restructure proposal,
  and a teaching scaffold. Shipped as source with build placeholders unfilled.
  A status brief joins them in 2.2.0.
- Decision block (`.decision`): recommendation, options considered, reversibility,
  and what would change the call. One per document.
- Seam (`.seam`): the one-line declaration required when a document shifts from
  general instruction to a specific application.
- Evidence note (`.note.evidence`): visually distinct from a caveat note.
- Opt-in dark theme via `data-theme="dark"` on `<html>`, or `data-theme="auto"` to
  follow the reader's system setting. Default is light and unchanged. Dark always
  prints light.
- Reading-size multiplier `--scale` on `:root`. Type scales, layout does not.
- `build.py check`: preflight command that mechanizes rules 3, 5, 6, 9, and 10.
- `build.py pdf` now takes an optional paper argument, `a4` or `letter`.
- `--lead` token, so prose leads follow the theme.
- `version` field in the SKILL.md frontmatter, and this file.

### Changed

- Typeface renamed to War Room Sans at the CSS level. The font
  files' internal name tables are untouched and still identify the typeface as
  Anthropic Sans Text. See the typeface notice in `README.md`.
- Fonts converted from OTF to woff2, roughly halving the embedded payload.
- Stylesheet extracted to `assets/report.css` as the single source of truth. Both
  templates now carry a style placeholder alongside the font placeholder, and
  `build.py inject` fills both. Documents that already have their CSS inline still
  inject correctly.
- Print page size changed from a hardcoded A4 to `size:auto`, so the same file
  prints correctly on A4 and US Letter.
- Diagram colors now come from `var()` tokens instead of hex, so figures follow
  the theme.
- Document footer gained an author slot.
- Section numbering must now be sequential with no gaps; `check` treats a break as
  a failure rather than a warning.

### Fixed

- `--faint` darkened from `#7A7A7A` to `#717171`. The old value scored 4.29:1 on
  the paper background and 4.01:1 on the summary well, failing WCAG AA on the
  smallest text in the document. The new value clears 4.5:1 on both.
- `.lead` had a hardcoded `#2E2E2E` that no theme could override.
- SKILL.md documented numeric table cells as `td.num`, which is the section-number
  style. The correct class is `td.num-c`. A document following the old text got
  red monospace table cells.
- SKILL.md described the lock block as "a single inverted dark block", contradicting
  rule 5 and the stylesheet, which specify a gold tint.
- The skill description said "cream paper" while the tokens specify a white page
  with a cream summary well.
- Both templates now carry a prose lead on every section, as rule 10 requires. They
  previously did not, and `check` reported it.

### Removed

- References to skills outside this package.
- Hardcoded output paths.
- The named image-generation provider for the optional hero illustration. Use
  whatever the environment has, or skip the illustration.

## 1.x

Internal versions. Not distributed, no changelog kept.
