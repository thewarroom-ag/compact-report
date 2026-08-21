#!/usr/bin/env python3
"""Compact Report build helper.

Usage:
  python3 build.py inject <doc.html> <out.html>
      Fills the build placeholders in doc.html and writes a self-contained
      out.html: the font placeholder takes the embedded Geist base64
      @font-face blocks, the style placeholder takes assets/report.css. The
      style placeholder is optional, so documents that already carry their
      CSS inline still work.

  python3 build.py check <doc.html>
      Preflight the document before you hand it over. Reports: unreplaced
      {{PLACEHOLDERS}}, unfilled build placeholders, remote asset references
      that break self-containment, duplicate or non-sequential section
      numbers, more than one lock block, more than two figures, and the
      final file size.

  python3 build.py pdf <doc.html> <out.pdf> [a4|letter]
      Renders a PDF with WeasyPrint. Paper defaults to a4; pass letter for
      US paper. Browsers get the paper from the print dialog, but WeasyPrint
      has no dialog, so it has to be told. WeasyPrint's CSS grid layout crashes
      on this template, so this injects overrides that switch grids to
      block/flex before rendering. Also strips any @import of remote fonts
      (build environments are often offline).

For a pixel-exact render of the two-column layout, print the HTML to PDF
from Chrome instead; the embedded @media print stylesheet handles it.

WeasyPrint is optional and only needed for the `pdf` command:
  pip install weasyprint
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
FONT_CSS = HERE.parent / "assets" / "fonts" / "fonts-base64.css"
STYLE_CSS = HERE.parent / "assets" / "report.css"

FONT_TOKEN = "/*" + "FONTS" + "*/"
STYLE_TOKEN = "/*" + "STYLE" + "*/"

CREDIT = ("/* Geist (c) 2023 Vercel, in collaboration with basement.studio. "
          "SIL Open Font License 1.1, embedded base64. */")

PDF_OVERRIDES = """
<style>
.grid{display:block;}
.card{margin-bottom:10px;break-inside:avoid;page-break-inside:avoid;}
.kpis{display:flex;gap:12px;}
.kpi{flex:1;}
.tl{display:block;}
.tl .when{display:block;padding:6px 0 1px;border:none;}
.tl .what{display:block;border-left:1px solid var(--rule);padding:1px 0 4px 12px;margin-bottom:2px;}
header{display:block;}
.meta{text-align:left;margin-top:6px;}
footer{display:block;}
footer span{display:inline-block;margin-right:24px;}
body{padding:0;font-size:9.5pt;line-height:1.4;}
@page{size:__PAPER__ portrait;margin:12mm 13mm;}
h1{font-size:17pt;}
.kpi .kv{font-size:14pt;}
</style>
</head>"""


def inject(src_path: str, out_path: str) -> None:
    html = pathlib.Path(src_path).read_text()
    faces = [l for l in FONT_CSS.read_text().splitlines() if l.startswith("@font-face")]
    if len(faces) != 3:
        sys.exit(f"expected 3 @font-face blocks in {FONT_CSS}, found {len(faces)}")
    if FONT_TOKEN not in html:
        sys.exit(f"no {FONT_TOKEN} placeholder in {src_path}")
    html = html.replace(FONT_TOKEN, "\n".join([CREDIT] + faces))

    # The stylesheet placeholder is optional: documents built before the stylesheet
    # was extracted carry their CSS inline and only need the fonts.
    if STYLE_TOKEN in html:
        html = html.replace(STYLE_TOKEN, STYLE_CSS.read_text().rstrip())

    out = pathlib.Path(out_path)
    out.write_text(html)
    print(f"wrote {out_path} ({out.stat().st_size/1024:.0f} KB)")


CARD_RE = re.compile(r'<div class="card\b[^"]*"[^>]*>')
NUM_RE = re.compile(r'class="num">(\d{2})<')
LABEL_RE = re.compile(r'class="label">([^<]*)<')
LEAD_RE = re.compile(r'<p class="lead">(.*?)</p>', re.DOTALL)
TAG_RE = re.compile(r"<[^>]+>")
FIGURE_RE = re.compile(r'class="fig"')
NUMERIC_RE = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?%?(?![\w])")


def _cards(html: str):
    """Split the document into card chunks. Cards are never nested."""
    starts = [m.start() for m in CARD_RE.finditer(html)]
    for i, a in enumerate(starts):
        b = starts[i + 1] if i + 1 < len(starts) else len(html)
        yield html[a:b]


def _text(fragment: str) -> str:
    return TAG_RE.sub(" ", fragment)


def check(src_path: str) -> None:
    p = pathlib.Path(src_path)
    html = p.read_text()
    problems, notes = [], []
    teaching = 'data-scale="teaching"' in html

    # --- self-containment and completeness -------------------------------
    stray = sorted(set(re.findall(r"\{\{[A-Z_0-9]+\}\}", html)))
    if stray:
        problems.append(f"unreplaced placeholders: {', '.join(stray)}")

    if FONT_TOKEN in html or STYLE_TOKEN in html:
        problems.append("unfilled build placeholder still present; run `inject`")
    elif "@font-face" not in html:
        problems.append("no @font-face block; the document is not self-contained")

    remote = sorted(set(re.findall(r"(?:src|href)=[\"']https?://[^\"']+", html)))
    remote += sorted(set(re.findall(r"@import url\(['\"]?https?://[^)]+", html)))
    if remote:
        problems.append("remote references break self-containment:\n    "
                        + "\n    ".join(r[:90] for r in remote))

    # --- rule 3: sequential section numbering ----------------------------
    nums = NUM_RE.findall(html)
    if nums:
        dupes = sorted({n for n in nums if nums.count(n) > 1})
        if dupes:
            problems.append(f"rule 3: duplicate section numbers {', '.join(dupes)}")
        want = [f"{i:02d}" for i in range(1, len(nums) + 1)]
        if not dupes and nums != want:
            problems.append(f"rule 3: numbering is {' '.join(nums)}, expected "
                            f"{' '.join(want)}; renumber the run")

    # --- rules 5, 9: block and figure budgets ----------------------------
    locks = html.count('class="card lock"')
    if locks > 1:
        problems.append(f"rule 5: {locks} lock blocks, maximum is 1")

    decisions = html.count('class="card decision"')
    if decisions > 1:
        problems.append(f"{decisions} decision blocks, maximum is 1")

    urgents = html.count('class="card urgent"')
    if urgents > 1:
        problems.append(f"rule 5: {urgents} urgent blocks, maximum is 1; "
                        "if two things are urgent, neither is")
    for card in _cards(html):
        if 'class="card urgent"' in card and 'class="ask"' not in card:
            problems.append("rule 5: urgent block has no ask strip; an urgent item "
                            "without a named owner and a date is a complaint")
        # gold means settled, red means open. A lock block full of open questions is
        # the most common misuse, and it is invisible to every other check here.
        if 'class="card lock"' in card:
            t = _text(card).lower()
            hits = [w for w in ("blocked", "blocker", "waiting on", "needs a decision",
                                "decision needed", "unresolved", "tbd", "to be decided",
                                "open question", "awaiting") if w in t]
            if hits:
                notes.append("rule 5: lock block reads as unresolved "
                             f"({', '.join(hits)}). Gold is for what is decided or "
                             "off-limits; open items go in an urgent block")

    figs = len(FIGURE_RE.findall(html))
    caps = html.count('class="figcap"')
    if figs > 2:
        problems.append(f"rule 9: {figs} figures, maximum is 2")
    if caps < figs:
        problems.append(f"rule 9: {figs} figure(s) but {caps} caption(s); "
                        "every diagram gets a numbered caption")

    # --- rule 9: diagram legibility floors -------------------------------
    small = [f for f in re.findall(r'<text[^>]*font-size="([\d.]+)"', html)
             if float(f) < 10]
    if small:
        notes.append(f"rule 9: diagram text below 10px ({', '.join(sorted(set(small)))}); "
                     "11px for anything that must survive print")
    thin = [w for w in re.findall(r'stroke-width="([\d.]+)"', html) if float(w) < 1.5]
    if thin:
        notes.append(f"rule 9: diagram strokes below 1.5px ({', '.join(sorted(set(thin)))}); "
                     "thinner lines drop out on a laser printer")

    # --- rule 10: a prose lead opens every section -----------------------
    leadless = []
    for card in _cards(html):
        if 'class="lead"' in card:
            continue
        n = NUM_RE.search(card)
        label = LABEL_RE.search(card)
        leadless.append(f"{n.group(1) if n else '??'} {label.group(1).strip() if label else ''}".strip())
    if leadless:
        notes.append(f"rule 10: no prose lead in section(s) {'; '.join(leadless)}")

    # --- rule 6: numbers belong in tables, not prose ---------------------
    prose = [("summary", m) for m in re.findall(r'<div class="summary">(.*?)</div>', html, re.DOTALL)]
    prose += [("lead", m) for m in LEAD_RE.findall(html)]
    heavy = []
    for kind, frag in prose:
        found = NUMERIC_RE.findall(_text(frag))
        if len(found) > 2:
            heavy.append(f"{kind} with {len(found)} ({', '.join(found[:5])})")
    if heavy:
        notes.append(f"rule 6: more than two numbers in prose: {'; '.join(heavy)}; "
                     "restructure into a table")

    # --- rule 10: extra requirements on the teaching scale ---------------
    if teaching:
        labels = [x.strip().lower() for x in LABEL_RE.findall(html)]
        if "terms" not in labels and 'class="def"' not in html:
            problems.append("rule 10: teaching scaffold has no Terms glossary; it is mandatory")
        if "worked example" not in labels:
            problems.append("rule 10: teaching scaffold has no worked example section; "
                            "it is mandatory")
        if len(nums) < 10:
            notes.append(f"teaching scaffold has {len(nums)} sections; the scale is 10-14")
        if 'class="seam"' not in html:
            notes.append("rule 10: no seam declared. If the document shifts from general "
                         "instruction to a specific application, say so at the seam")

    # --- summary ---------------------------------------------------------
    kb = p.stat().st_size / 1024
    scale = "teaching" if teaching else "working"
    notes.insert(0, f"{scale} scaffold: {len(nums)} sections, {figs} figure(s), "
                    f"{locks} lock, {decisions} decision, {kb:.0f} KB")
    if kb > 900:
        notes.append("over 900 KB: check for a raster image that should be an SVG")

    for n in notes:
        print(f"  note  {n}")
    for pr in problems:
        print(f"  FAIL  {pr}")
    if problems:
        sys.exit(1)
    print("  ok    ready to hand over")


PAPER = {"a4": "A4", "letter": "Letter"}


def pdf(src_path: str, out_path: str, paper: str = "a4") -> None:
    if paper.lower() not in PAPER:
        sys.exit(f"unknown paper {paper!r}; use a4 or letter")
    try:
        from weasyprint import HTML
    except ImportError:
        sys.exit("weasyprint not installed. `pip install weasyprint`, or print to PDF "
                 "from Chrome for a pixel-exact two-column render.")
    html = pathlib.Path(src_path).read_text()
    html = re.sub(r"@import url\(['\"]?https?://[^)]*\);", "", html)
    html = html.replace("</head>", PDF_OVERRIDES.replace("__PAPER__", PAPER[paper.lower()]))
    HTML(string=html).write_pdf(out_path)
    print(f"wrote {out_path} on {PAPER[paper.lower()]} "
          "(single-column; use Chrome print for two-column)")


if __name__ == "__main__":
    args = sys.argv[1:]
    cmd = args[0] if args else ""
    if cmd == "inject" and len(args) == 3:
        inject(args[1], args[2])
    elif cmd == "check" and len(args) == 2:
        check(args[1])
    elif cmd == "pdf" and len(args) in (3, 4):
        pdf(args[1], args[2], args[3] if len(args) == 4 else "a4")
    else:
        print(__doc__)
        sys.exit(0 if not args else 2)
