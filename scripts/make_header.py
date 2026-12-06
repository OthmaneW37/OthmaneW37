"""Generate the animated "terminal RAG" header (dark + light) for the profile README.

Run:  python scripts/make_header.py
Writes assets/header-dark.svg and assets/header-light.svg.
Edit LINES below to change the text; everything else is layout.
"""
from pathlib import Path
from xml.sax.saxutils import escape

W, H = 900, 362
PAD_X, TOP = 34, 86
LH = 25  # line height

THEMES = {
    "dark": dict(bg="#0d1117", bar="#161b22", border="#30363d", fg="#e6edf3", dim="#7d8590",
                 prompt="#3fb950", accent="#58a6ff", cite="#d2a8ff", warn="#e3b341"),
    "light": dict(bg="#ffffff", bar="#f6f8fa", border="#d0d7de", fg="#1f2328", dim="#656d76",
                  prompt="#1a7f37", accent="#0969da", cite="#8250df", warn="#9a6700"),
}

# Each line: list of (text, colour key). Delay is computed from order.
LINES = [
    [("othmane@casablanca", "prompt"), (":~$ ", "dim"), ('rag.query("who is othmane?")', "fg")],
    [("› retrieving 30+ repos · reranking · grounding answer… ", "dim"), ("done", "prompt")],
    [("", "fg")],
    [("» ", "accent"), ("AI & Data engineering student — EMSI Casablanca × Université Côte d'Azur (M2 IA2)", "fg")],
    [("» ", "accent"), ("Builds RAG / GraphRAG, multi-agent systems and data platforms ", "fg"), ("[1][2]", "cite")],
    [("» ", "accent"), ("Fine-tunes speech models for a low-resource language: Tachelhit ", "fg"), ("[3]", "cite")],
    [("» ", "accent"), ("Trains game AI by neuroevolution, for fun and for class ", "fg"), ("[4]", "cite")],
    [("» ", "accent"), ("Seeking a 4–6 month PFE internship · Feb 2027 · France / Casablanca", "warn")],
    [("", "fg")],
    [("sources: ", "dim"), ("[1] AI-Gateway  [2] BlueBuzz  [3] tachelhit-asr  [4] LeGardienDuBrouillard", "cite")],
]

TYPE_DUR = 1.6     # seconds to type the command
FIRST_DELAY = 0.4
STEP = 0.45        # delay between answer lines


def build(theme: dict) -> str:
    t = theme
    font = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'role="img" aria-label="Othmane Moussawi — AI and Data engineering student. Builds RAG, multi-agent '
           f'systems, data platforms and speech models. Seeking a 4 to 6 month PFE internship from February 2027.">']
    out.append(f"""<style>
  text {{ font-family:{font}; font-size:15px; white-space:pre; }}
  .l {{ opacity:0; animation:show .25s ease-out forwards; }}
  @keyframes show {{ to {{ opacity:1; }} }}
  @keyframes type {{ from {{ width:0; }} }}
  @keyframes blink {{ 50% {{ opacity:0; }} }}
  .cursor {{ animation:blink 1s step-end infinite; }}
  @media (prefers-reduced-motion: reduce) {{ .l {{ animation:none; opacity:1; }} #typeclip rect {{ animation:none; }} }}
</style>""")
    # window
    out.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>')
    out.append(f'<path d="M1 13 a12 12 0 0 1 12 -12 h{W-26} a12 12 0 0 1 12 12 v29 h-{W-2} z" fill="{t["bar"]}"/>')
    out.append(f'<line x1="1" y1="42" x2="{W-1}" y2="42" stroke="{t["border"]}"/>')
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        out.append(f'<circle cx="{24+i*20}" cy="21" r="6" fill="{c}"/>')
    out.append(f'<text x="{W/2}" y="26" text-anchor="middle" fill="{t["dim"]}" style="font-size:13px">'
               f'othmane — profile-rag — 90×12</text>')

    # command line: typed via a growing clip rect
    cmd_w = sum(len(s) for s, _ in LINES[0]) * 9.05 + 4
    out.append(f'<defs><clipPath id="typeclip"><rect x="{PAD_X-2}" y="{TOP-20}" width="{cmd_w}" height="28" '
               f'style="animation:type {TYPE_DUR}s steps({sum(len(s) for s,_ in LINES[0])}) {FIRST_DELAY}s both"/>'
               f'</clipPath></defs>')

    def spans(parts):
        return "".join(f'<tspan fill="{t[k]}">{escape(s)}</tspan>' for s, k in parts)

    out.append(f'<text x="{PAD_X}" y="{TOP}" clip-path="url(#typeclip)">{spans(LINES[0])}</text>')
    d = FIRST_DELAY + TYPE_DUR + 0.3
    for i, parts in enumerate(LINES[1:], start=1):
        y = TOP + i * LH
        if not parts[0][0]:
            continue
        out.append(f'<text class="l" x="{PAD_X}" y="{y}" style="animation-delay:{d:.2f}s">{spans(parts)}</text>')
        d += STEP if i > 1 else 0.9
    # final prompt + blinking cursor
    y = TOP + len(LINES) * LH
    out.append(f'<g class="l" style="animation-delay:{d:.2f}s"><text x="{PAD_X}" y="{y}">'
               f'{spans([("othmane@casablanca", "prompt"), (":~$ ", "dim")])}</text>'
               f'<rect class="cursor" x="{PAD_X + 22*9.05}" y="{y-14}" width="9" height="18" fill="{t["fg"]}"/></g>')
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent / "assets"
    root.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        (root / f"header-{name}.svg").write_text(build(theme), encoding="utf-8")
        print("wrote", root / f"header-{name}.svg")
