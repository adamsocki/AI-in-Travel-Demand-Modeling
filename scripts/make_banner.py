"""Rebuild assets/banner-index.svg from the paper index.

One column per workflow stage (papers/01-...md to papers/08-...md), one square
per paper entry (#### heading). Filled = published, hollow = preprint only.
Terracotta = uses a language model (a `Method:` tag naming an LLM or language
model), teal = other AI methods. Colors follow vivekyadav26.github.io.

Animation (CSS, plays once): papers drop into their columns in order of
publication year (the year in each heading), while a year counter ticks in the
top right; the counts appear at the end. Viewers who ask for reduced motion
see the finished picture.

    python scripts/make_banner.py

Run it after adding or editing papers. Standard library only.
"""
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "banner-index.svg"

# Short two-line labels, in the order of papers/README.md.
STAGES = [
    ("Data &", "OD"), ("Population", "synthesis"), ("Activities", "& tours"),
    ("Travel", "choice"), ("Routes &", "assignment"), ("Calibration", "& validation"),
    ("Forecasting", "& scenarios"), ("Reviews &", "benchmarks"),
]

# Website theme (styles/themes/ivory_teal.scss)
BG, TEAL, TERRA, MUTED, BORDER = "#F8F7F2", "#204E4A", "#B66A46", "#55626B", "#D8DDD5"
SERIF = "'Source Serif 4', Georgia, 'Times New Roman', serif"
SANS = "Inter, 'Segoe UI', Helvetica, Arial, sans-serif"

W, H = 1280, 360
COL_X0, COL_W = 512, 96          # first column's left edge, column pitch
SQ, GAP, PER_ROW = 18, 5, 3       # mark size, gap, marks per row
BASE = 252                        # baseline the stacks sit on


def read_stage(path):
    text = path.read_text(encoding="utf-8")
    papers = []
    for entry in re.split(r"\n(?=#### )", text)[1:]:
        status = re.search(r"\*\*Status:\*\*\s*([^\n]+)", entry)
        status = status.group(1).strip().lower() if status else ""
        methods = re.findall(r"`Method: ([^`]+)`", entry)
        llm = any("llm" in m.lower() or "language model" in m.lower() for m in methods)
        year = re.search(r",\s*(\d{4})\)\s*$", entry.split("\n", 1)[0])
        papers.append({"published": status.startswith("published"), "llm": llm,
                       "year": int(year.group(1)) if year else 9999})
    # Stack order, bottom up: oldest first, so the columns fill as the years pass.
    papers.sort(key=lambda p: (p["year"], not p["llm"], not p["published"]))
    return papers


def square(x, y, p, delay=None):
    color = TERRA if p["llm"] else TEAL
    anim = f' class="m" style="animation-delay:{delay:.2f}s"' if delay is not None else ""
    if p["published"]:
        return f'<rect x="{x}" y="{y}" width="{SQ}" height="{SQ}" fill="{color}"{anim}/>'
    # Hollow: stroke drawn inside the same footprint.
    return (f'<rect x="{x + 1}" y="{y + 1}" width="{SQ - 2}" height="{SQ - 2}" '
            f'fill="none" stroke="{color}" stroke-width="2"{anim}/>')


def timeline(stages):
    """Delay for each paper, and (year, start, duration) for the year counter.
    Each year gets time in proportion to its papers; within a year the papers
    sweep left to right across the stages."""
    years = sorted({p["year"] for s in stages for p in s})
    t, delays, segments = 0.4, {}, []
    for y in years:
        batch = [(i, j) for i, s in enumerate(stages) for j, p in enumerate(s) if p["year"] == y]
        seg = 0.35 + 0.06 * len(batch)
        for k, key in enumerate(batch):
            delays[key] = t + seg * k / max(len(batch), 1)
        segments.append((y, t, seg))
        t += seg
    return delays, segments, t


def main():
    files = sorted((ROOT / "papers").glob("0[1-8]-*.md"))
    stages = [read_stage(f) for f in files]
    total = sum(len(s) for s in stages)
    llm_share = round(100 * sum(p["llm"] for s in stages for p in s) / max(total, 1))

    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
         '<title id="t">AI in Travel Demand Modeling</title>',
         f'<desc id="d">{total} indexed papers by stage of the travel demand modeling workflow: '
         + escape("; ".join(f"{a} {b}: {len(s)}" for (a, b), s in zip(STAGES, stages)))
         + f". {llm_share} percent use a language model.</desc>",
         f'<style>'
         '.m{animation:drop .45s cubic-bezier(.3,1.4,.6,1) both;transform-box:fill-box}'
         '@keyframes drop{from{opacity:0;transform:translateY(-14px)}to{opacity:1;transform:none}}'
         '.yr{opacity:0;animation:yr linear both}'
         '@keyframes yr{0%{opacity:0}8%{opacity:1}88%{opacity:1}100%{opacity:0}}'
         '.end{animation:fade .6s ease-out both}'
         '@keyframes fade{from{opacity:0}to{opacity:1}}'
         '@media (prefers-reduced-motion:reduce){.m,.end{animation:none}.yr{display:none}}'
         '</style>',
         f'<rect width="{W}" height="{H}" fill="{BG}"/>',
         f'<text x="56" y="112" font-family="{SERIF}" font-weight="600" font-size="44" fill="{TEAL}">AI in Travel</text>',
         f'<text x="56" y="164" font-family="{SERIF}" font-weight="600" font-size="44" fill="{TEAL}">Demand Modeling</text>',
         f'<text x="56" y="206" font-family="{SANS}" font-size="19" fill="{MUTED}">{total} papers, by stage of the model</text>']

    # Legend
    ly = 262
    legend = [({"published": True, "llm": True}, "uses a language model"),
              ({"published": True, "llm": False}, "other AI methods"),
              ({"published": False, "llm": False}, "preprint only")]
    for i, (p, label) in enumerate(legend):
        y = ly + i * 28
        o.append(square(56, y - 14, p))
        o.append(f'<text x="86" y="{y}" font-family="{SANS}" font-size="16" fill="{MUTED}">{label}</text>')

    # Columns
    o.append(f'<line x1="{COL_X0 - 12}" y1="{BASE + 8}" x2="{COL_X0 + 8 * COL_W - 12}" y2="{BASE + 8}" stroke="{BORDER}" stroke-width="2"/>')
    delays, segments, end = timeline(stages)
    for y, start, seg in segments:
        label = str(y) if y != 9999 else "undated"
        o.append(f'<text class="yr" style="animation-delay:{start:.2f}s;animation-duration:{seg:.2f}s" x="{W - 40}" y="64" '
                 f'text-anchor="end" font-family="{SERIF}" font-weight="600" font-size="30" fill="{TERRA}">{label}</text>')
    for i, ((l1, l2), papers) in enumerate(zip(STAGES, stages)):
        x0 = COL_X0 + i * COL_W
        for j, p in enumerate(papers):
            row, col = divmod(j, PER_ROW)
            o.append(square(x0 + col * (SQ + GAP), BASE - SQ - row * (SQ + GAP), p, delays[(i, j)]))
        rows = -(-len(papers) // PER_ROW) if papers else 0
        top = BASE - rows * (SQ + GAP) - (0 if rows else SQ)
        o.append(f'<text class="end" style="animation-delay:{end:.2f}s" x="{x0}" y="{top - 12}" font-family="{SERIF}" font-weight="600" font-size="24" fill="{TEAL}">{len(papers)}</text>')
        o.append(f'<text x="{x0}" y="{BASE + 36}" font-family="{SANS}" font-weight="600" font-size="15" fill="{TEAL}">{escape(l1)}</text>')
        o.append(f'<text x="{x0}" y="{BASE + 56}" font-family="{SANS}" font-weight="600" font-size="15" fill="{TEAL}">{escape(l2)}</text>')
    o.append("</svg>")
    OUT.write_text("\n".join(o) + "\n", encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)}: {total} papers, {llm_share}% language-model based")


if __name__ == "__main__":
    main()
