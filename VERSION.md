# Version

**Current: 3.1.0**

Check `CHANGELOG.md` for what changed and why.

---

## What is constitutional

These are the parts that make the format what it is. They do not change without a
document that demonstrably reads worse for the current rule.

**One self-contained file.** No network dependency, no external stylesheet, no linked
font, no remote image. A document has to render on a laptop with no internet and none
of these files installed, five years from now. Everything else in this list is a
preference. This one is the product.

**Density is the point.** Body type at 12.5px, tight padding, two-column grids. A
compact report that breathes like a slide deck has stopped being a compact report.
The `--scale` multiplier exists so a reader can enlarge it without the author
loosening it.

**Sequential section numbers.** Every card carries one, they run 01 upward with no
gaps, and they exist so a person can say "kill 07" and be understood.

**Numbers live in tables and tiles, not prose.** More than two in a paragraph means
the paragraph should have been a table.

**Gold means settled, red means open.** The lock block is for what is decided or
off-limits. The urgent block is for the one thing waiting on somebody. Getting these
backwards makes a document read as calm about the thing that is on fire.

**Every color comes from a token.** Including inside SVG diagrams. A hex literal
anywhere is a bug, because it cannot follow the theme.

**Diagrams explain, they never decorate.** Two per document, each earning its place
against the question "would a table say this". No icons, at any size, for any reason.

**A prose lead opens every section.** Two to four sentences saying why the section
exists, before any data arrives.

**No em dashes.**

---

## What is free to change

Palette values. The type scale. Grid gaps and card padding. Section runs in
`document-types.md`. Which document types exist at all. The example set. Anything in
`scripts/build.py` that is convenience rather than enforcement.

These are calibration. Calibration should move when a document looks wrong.

---

## When the number goes up

**Major (2.x to 3.0):** anything that makes an existing document stop passing
`build.py check`, or that changes what a block means. Renaming a class, retiring a
pattern, or inverting a color role. If a document built under the old version would
now mislead a reader, it is a major bump and the changelog says so at the top.

**Minor (2.1 to 2.2):** new blocks, new document types, new examples, new checks that
only warn, wording. Existing documents still build and still mean what they meant.

**Patch:** fixes that change no output. A contrast correction is a patch only if the
color role is unchanged.

---

## Changing anything

1. Make the change in the single source. Stylesheet edits go in `assets/report.css`,
   never inside a template and never inside a built document.
2. Build both templates and all four examples. They must pass `build.py check` with no
   FAIL, and you must be able to say why any note is standing.
3. Look at it. Light, dark, and 375px wide. A rule that passes the checker and looks
   wrong on a phone is not fixed.
4. If the change is a rule rather than a value, teach `build.py check` to enforce it,
   or write down why it cannot be mechanized.
5. Update `CHANGELOG.md` with what changed and what made you change it.

The urgent block exists because a status brief was written against version 2.0.0 and
the only prominent block available was the wrong one. Every rule here that sounds
oddly specific is a scar.
