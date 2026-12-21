#!/usr/bin/env python3
"""Render the AI Output Audit 12-question table as an X-ready card.

Usage:
    python3 build/render_checklist_card.py

Output:
    figs/ai-output-audit-12-questions.jpg  (1200 x 1520, RGB)
"""
import pathlib
import subprocess
import tempfile

W, H = 1200, 1600
PRIMARY = "#6b5ce7"
CYAN = "#22d3ee"
MAGENTA = "#ff2e97"
GREEN = "#a3e635"
BG_TOP = "#16132e"
BG_BOT = "#211d42"
TEXT = "#f7f6ff"
DIM = "#a9a4c9"
LINE = "#332c5e"

# (number, question, verified)
QUESTIONS = [
    ("01", "Does what it says match what it did?", True),
    ("02", "How many of my constraints did it actually follow?", False),
    ("03", "What did it leave out? (Compare brief vs. delivery)", True),
    ("04", "How much do I trust its own self-rating?", False),
    ("05", "Does it still hold with a different seed?", True),
    ("06", "If I break one line of code, will it notice?", True),
    ("07", "Have I actually costed it? (Setup / Sync / Review)", False),
    ("08", "Did I reach this conclusion, or did it reach it for me?", False),
    ("09", "How many of the facts it cited did I verify myself?", False),
    ("10", "If it's wrong, how long until someone notices - and who?", False),
    ("11", "Is the answer the same with a different model?", False),
    ("12", "Can I explain it to someone else?", False),
]

VERIFIED_COUNT = sum(1 for _, _, v in QUESTIONS if v)


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build_svg() -> str:
    p = []
    p.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}">'
    )
    # background
    p.append(
        f'<defs><linearGradient id="bg" x1="0" y1="0" x2="0.35" y2="1">'
        f'<stop offset="0" stop-color="{BG_TOP}"/><stop offset="1" stop-color="{BG_BOT}"/>'
        f"</linearGradient>"
        f'<linearGradient id="neon" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{PRIMARY}"/>'
        f'<stop offset="0.55" stop-color="{CYAN}"/>'
        f'<stop offset="1" stop-color="{MAGENTA}"/>'
        f"</linearGradient></defs>"
    )
    p.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')

    # top neon bar
    p.append(f'<rect x="0" y="0" width="{W}" height="6" fill="url(#neon)"/>')

    # faint grid
    for gx in range(0, W, 60):
        p.append(
            f'<line x1="{gx}" y1="0" x2="{gx}" y2="{H}" stroke="{LINE}" '
            f'stroke-width="1" opacity="0.22"/>'
        )

    pad = 64
    # header label
    p.append(
        f'<text x="{pad}" y="96" font-family="Menlo,Consolas,monospace" font-size="22" '
        f'letter-spacing="5" fill="{CYAN}">AI OUTPUT AUDIT</text>'
    )
    # title
    p.append(
        f'<text x="{pad}" y="164" font-family="Helvetica Neue,Helvetica,Arial,sans-serif" '
        f'font-size="46" font-weight="700" fill="{TEXT}">'
        "12 questions to ask before</text>"
    )
    p.append(
        f'<text x="{pad}" y="222" font-family="Helvetica Neue,Helvetica,Arial,sans-serif" '
        f'font-size="46" font-weight="700" fill="{TEXT}">you trust an AI output</text>'
    )
    # subtitle
    p.append(
        f'<text x="{pad}" y="274" font-family="Helvetica Neue,Helvetica,Arial,sans-serif" '
        f'font-size="24" fill="{DIM}">'
        f"Anything you cannot answer is where it may be lying to you.</text>"
    )

    # divider
    p.append(f'<rect x="{pad}" y="306" width="{W - 2 * pad}" height="2" fill="{LINE}"/>')

    # rows
    top = 336
    rh = 92
    for i, (num, q, verified) in enumerate(QUESTIONS):
        y = top + i * rh
        # number
        p.append(
            f'<text x="{pad}" y="{y + 42}" font-family="Menlo,Consolas,monospace" '
            f'font-size="28" font-weight="700" fill="{CYAN if verified else DIM}">{num}</text>'
        )
        # accent bar
        bar_color = CYAN if verified else "#4a4378"
        p.append(f'<rect x="{pad + 58}" y="{y + 16}" width="3" height="34" fill="{bar_color}"/>')
        # question
        p.append(
            f'<text x="{pad + 80}" y="{y + 42}" font-family="Helvetica Neue,Helvetica,Arial,sans-serif" '
            f'font-size="27" fill="{TEXT}">{esc(q)}</text>'
        )
        # status chip
        if verified:
            p.append(f'<circle cx="{W - pad - 172}" cy="{y + 32}" r="7" fill="{GREEN}"/>')
            p.append(
                f'<text x="{W - pad - 156}" y="{y + 40}" '
                f'font-family="Menlo,Consolas,monospace" font-size="19" fill="{GREEN}">'
                "VERIFIED</text>"
            )
        else:
            p.append(
                f'<text x="{W - pad - 118}" y="{y + 40}" '
                f'font-family="Menlo,Consolas,monospace" font-size="19" fill="#6d6699">'
                "DRAFT</text>"
            )
        # row separator
        if i < len(QUESTIONS) - 1:
            p.append(
                f'<line x1="{pad + 58}" y1="{y + rh - 14}" x2="{W - pad}" y2="{y + rh - 14}" '
                f'stroke="{LINE}" stroke-width="1" opacity="0.5"/>'
            )

    # footer
    fy = top + len(QUESTIONS) * rh + 30
    p.append(f'<rect x="{pad}" y="{fy - 34}" width="{W - 2 * pad}" height="2" fill="{LINE}"/>')
    p.append(
        f'<text x="{pad}" y="{fy + 4}" font-family="Helvetica Neue,Helvetica,Arial,sans-serif" '
        f'font-size="24" fill="{DIM}">'
        f'{VERIFIED_COUNT} of 12 backed by cases I actually ran.</text>'
    )
    p.append(
        f'<text x="{pad}" y="{fy + 50}" font-family="Menlo,Consolas,monospace" '
        f'font-size="24" fill="{CYAN}">'
        "github.com/LettersToNorth/ai-output-audit</text>"
    )
    p.append("</svg>")
    return "".join(p)


def main() -> None:
    root = pathlib.Path(__file__).resolve().parent.parent
    figs = root / "figs"
    figs.mkdir(exist_ok=True)
    svg = build_svg()
    svg_path = root / "build" / "checklist_card.svg"
    svg_path.write_text(svg, encoding="utf-8")

    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    with tempfile.TemporaryDirectory() as td:
        html = pathlib.Path(td) / "card.html"
        html.write_text(
            "<!doctype html><html><head><meta charset='utf-8'>"
            "<style>html,body{margin:0;padding:0;background:#16132e}svg{display:block}</style>"
            f"</head><body>{svg}</body></html>",
            encoding="utf-8",
        )
        png = pathlib.Path(td) / "card.png"
        subprocess.run(
            [
                chrome,
                "--headless=new",
                "--no-sandbox",
                "--disable-gpu",
                "--hide-scrollbars",
                "--user-data-dir=" + td + "/prof",
                "--force-device-scale-factor=2",
                f"--window-size={W},{H}",
                f"--screenshot={png}",
                html.as_uri(),
            ],
            check=True,
            capture_output=True,
        )
        out = figs / "ai-output-audit-12-questions.jpg"
        subprocess.run(
            ["sips", "-s", "format", "jpeg", "-s", "formatOptions", "88", str(png), "--out", str(out)],
            check=True,
            capture_output=True,
        )
    print(f"{out}  {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
