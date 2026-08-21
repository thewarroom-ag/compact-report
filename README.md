# Compact Report

Dense single-page HTML documents for plans, pivots, restructure proposals, and decision
memos. One self-contained file, no network dependency, opens anywhere and still opens in
five years.

It is not software. It is a stylesheet, two templates, and a set of rules about what goes
in a document and what does not. Anything you can hand files to should run it.

Authored by Shadow, CEO, The War Room.

---

## Install

Clone it into your skills directory:

```bash
git clone https://github.com/thewarroom-ag/compact-report.git ~/.claude/skills/compact-report
```

Restart your session and the skill is available. That is the whole install.

For other agent tools, put the folder wherever that tool reads skills from, or just point
the model at `SKILL.md` and the `references/` folder.

Nothing is fetched from the network, at install time or at build time. There are no Python
dependencies for the default path. WeasyPrint is optional and only needed for
`build.py pdf`; the better PDF route is printing the HTML from Chrome, which renders the
two-column layout exactly.

---

## Quick use

Ask for a scaffold in conversation: "put this in a compact scaffold", "one-pager this",
"decision memo". The skill produces a single HTML file. Iterate by section number:
"update 04", "kill the lock block", "add a 09 for the timeline".

To build by hand:

```bash
cp references/template.html draft.html
```

Fill in the content, then fill the build placeholders and preflight it:

```bash
python3 scripts/build.py inject draft.html out.html
```

```bash
python3 scripts/build.py check out.html
```

`check` mechanizes the rules that can be checked mechanically: unreplaced
`{{PLACEHOLDERS}}`, unfilled build placeholders, remote references that would break
self-containment, duplicate or non-sequential section numbers, block and figure budgets,
uncaptioned figures, diagram text and strokes below the legibility floors, sections
missing a prose lead, more than two numbers in a prose paragraph, and on teaching
scaffolds the mandatory worked example and glossary.

To read one of the bundled examples, inject it first:

```bash
python3 scripts/build.py inject examples/Cost_Of_Delay_Teaching_Scaffold.html /tmp/example.html
```

For a PDF, print from Chrome for an exact two-column render, or:

```bash
python3 scripts/build.py pdf out.html out.pdf letter
```

## What is in the box

| Path | What it is |
|---|---|
| `SKILL.md` | The skill definition: triggers, rules, structural patterns, build workflow. |
| `VERSION.md` | What is constitutional, what is free to change, and when the number moves. |
| `CHANGELOG.md` | What changed between versions. |
| `assets/report.css` | The stylesheet. Single source of truth. Edit here, never in a template. |
| `assets/fonts/` | Three woff2 weights plus the pre-encoded base64 CSS. |
| `references/template.html` | Working-scaffold skeleton. Every pattern in one file. |
| `references/template-teaching.html` | Standalone-teaching skeleton, 12 sections. |
| `references/document-types.md` | Canonical section runs for six document types. |
| `references/design-tokens.md` | Palette, themes, type scale, layout, blocks, diagram rules. |
| `examples/` | Four finished documents, shipped as source. One per common document type. |
| `scripts/build.py` | `inject`, `check`, `pdf`. |
| `LICENSE` | Source-available, attribution required. Read the typeface carve-out. |

## Themes and reading size

Documents are light by default. For a dark ground, set `data-theme="dark"` on the `<html>`
element, or `data-theme="auto"` to follow the reader's system setting. Dark documents always
print light.

To scale the type without touching the layout, set `--scale` on `:root`: `1.15` for
comfortable reading, `1.3` for presentation. Print sizes are deliberately outside the
multiplier.

## Typeface

The bundled typeface is **Geist**, (c) 2023 Vercel, in collaboration with basement.studio,
licensed under the **SIL Open Font License 1.1**. The full licence text ships in
`assets/fonts/OFL.txt`.

The font files are unmodified and their name tables are intact, so any inspector reports
Geist as the family. The OFL declares no Reserved Font Name for Geist, and this package
does not rename it. Redistribute this skill, and anything built with it, freely. The OFL
asks only that the font not be sold on its own and that the licence travel with the files,
which it does.

Swapping the face is straightforward if you want a different one. The stylesheet depends
on nothing but a three-weight sans at 400/500/700:

1. Put the replacement woff2 files in `assets/fonts/`.
2. Regenerate `assets/fonts/fonts-base64.css`, one `@font-face` per line (`build.py inject`
   reads it line by line), keeping the weights 400/500/700.
3. Update `--f-body` in `assets/report.css` and the `font-family` attribute on the diagram
   SVGs in `references/`.

If the base64 block is stripped entirely, the template falls back to the system sans stack
and still renders correctly, just not in Geist.

---

## License

Source-available, attribution required. Use it for anything including paid client work,
change it to suit you, do not repackage and sell it, keep the credit line. Full terms in
[LICENSE](LICENSE).

The bundled typeface is a third party's and is explicitly carved out of that grant. See
the notice above before redistributing.

## Contributing

Pull requests welcome. If you are changing a rule rather than a value, read `VERSION.md`
first: it says which parts are constitutional and what a change has to clear before it
lands.
