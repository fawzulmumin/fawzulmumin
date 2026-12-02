"""Generate assets/banner.svg (animated GitHub profile header).

Edit the SETTINGS below, then run:  python scripts/make_banner.py
"""
import math
import random

# ---------------- SETTINGS ----------------
KICKER = "FAWZUL AZHIM MUMIN"          # small text above the title
TITLE = "Data Analyst"                 # big title
SUBTITLE = "Turning data into decisions"
CHIPS = ["SQL", "Python", "Text-to-SQL", "RAG", "Data Pipelines"]

CYCLE = 8.0        # seconds per chart loop (bars grow -> line draws -> hold -> reset)
LOOP = True        # False = play once and stay
BARS = [30, 44, 37, 56, 50, 68, 63, 80, 76, 96]   # bar heights (max ~110)

BG = ["#0a1628", "#103448", "#0c4a5a"]   # background gradient, left -> right
ACCENT = "#5eead4"   # teal: kicker, nodes, chip borders
GOLD = "#fbbf24"     # trend line and title underline
BAR = "#38bdf8"      # bar colour
TEXT = "#ffffff"
SUBTEXT = "#e2e8f0"
SEED = 7             # change to reshuffle the network dots
# ------------------------------------------

W, H = 854, 220
random.seed(SEED)
rep = 'repeatCount="indefinite"' if LOOP else 'fill="freeze"'
font = "-apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, Inter, Helvetica, Arial, sans-serif"


def kt(*fractions):
    return ";".join(f"{f:.3f}" for f in fractions)


bx0, bw, gap, base = 40, 16, 8, 200
rects, pts = [], []
for i, v in enumerate(BARS):
    x = bx0 + i * (bw + gap)
    s = 0.02 + 0.025 * i            # staggered start inside the cycle
    e = s + 0.12
    if LOOP:
        h = f'<animate attributeName="height" values="0;0;{v};{v};0" keyTimes="{kt(0, s, e, 0.9, 1)}" dur="{CYCLE}s" {rep}/>'
        y = f'<animate attributeName="y" values="{base};{base};{base - v};{base - v};{base}" keyTimes="{kt(0, s, e, 0.9, 1)}" dur="{CYCLE}s" {rep}/>'
    else:
        h = f'<animate attributeName="height" from="0" to="{v}" dur="1s" begin="{s * CYCLE:.2f}s" fill="freeze"/>'
        y = f'<animate attributeName="y" from="{base}" to="{base - v}" dur="1s" begin="{s * CYCLE:.2f}s" fill="freeze"/>'
    rects.append(f'<rect x="{x}" y="{base - v}" width="{bw}" height="{v}" rx="3" fill="{BAR}" fill-opacity="0.2">{h}{y}</rect>')
    pts.append((x + bw / 2, base - v - 10))

poly = " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)
L = sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
if LOOP:
    line_anim = f'<animate attributeName="stroke-dashoffset" values="{L:.0f};{L:.0f};0;0;{L:.0f}" keyTimes="{kt(0, 0.3, 0.55, 0.88, 1)}" dur="{CYCLE}s" {rep}/>'
else:
    line_anim = f'<animate attributeName="stroke-dashoffset" from="{L:.0f}" to="0" dur="1.6s" begin="{0.3 * CYCLE:.2f}s" fill="freeze"/>'

dots = []
for i, (x, y) in enumerate(pts):
    t = 0.3 + 0.25 * i / (len(pts) - 1)
    if LOOP:
        a = f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="{kt(0, t, t + 0.02, 0.88, 1)}" dur="{CYCLE}s" {rep}/>'
    else:
        a = f'<animate attributeName="opacity" from="0" to="1" dur="0.3s" begin="{t * CYCLE:.2f}s" fill="freeze"/>'
    dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="{GOLD}" opacity="0">{a}</circle>')

nodes = [(random.randint(10, 330), random.randint(10, 90)) for _ in range(18)]
lines = ""
for i, a in enumerate(nodes):
    for b in nodes[i + 1:]:
        d = math.dist(a, b)
        if d < 75:
            lines += f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{ACCENT}" stroke-opacity="{0.25 * (1 - d / 75):.2f}"/>'
circ = "".join(
    f'<circle cx="{x}" cy="{y}" r="2.5" fill="{ACCENT}"><animate attributeName="opacity" values="0.25;0.9;0.25" '
    f'dur="{random.uniform(2.5, 5):.1f}s" begin="{random.uniform(0, 3):.1f}s" repeatCount="indefinite"/></circle>'
    for x, y in nodes)

cw = [len(c) * 7.4 + 24 for c in CHIPS]
x = W - 36
chipsvg = ""
for c, w in reversed(list(zip(CHIPS, cw))):
    x -= w
    chipsvg = (f'<g><rect x="{x:.0f}" y="158" width="{w:.0f}" height="26" rx="13" fill="#ffffff" fill-opacity="0.07" '
               f'stroke="{ACCENT}" stroke-opacity="0.55"/><text x="{x + w / 2:.0f}" y="175.5" text-anchor="middle" class="chip">{c}</text></g>') + chipsvg
    x -= 8

title_w = len(TITLE) * 21.5   # rough width of the title at 40px bold
svg = f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{KICKER.title()}, {TITLE}">
  <title>{KICKER.title()}, {TITLE}</title>
  <style>
    .kick {{ font: 600 13px {font}; letter-spacing: 2px; fill: {ACCENT}; }}
    .name {{ font: 800 40px {font}; fill: {TEXT}; }}
    .sub  {{ font: 500 17px {font}; fill: {SUBTEXT}; }}
    .chip {{ font: 500 12px {font}; fill: {SUBTEXT}; }}
    .fade {{ opacity: 0; animation: in 0.9s ease-out forwards; }}
    .d1 {{ animation-delay: 0.1s; }} .d2 {{ animation-delay: 0.35s; }} .d3 {{ animation-delay: 0.6s; }} .d4 {{ animation-delay: 0.85s; }}
    .shine {{ animation: shine {CYCLE}s ease-in-out infinite; }}
    @keyframes in {{ from {{ opacity: 0; transform: translateY(8px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes shine {{ 0%, 60% {{ opacity: 1; }} 70% {{ opacity: 0.55; }} 80%, 100% {{ opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{ .fade, .shine {{ animation: none; opacity: 1; }} }}
  </style>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{BG[0]}"/><stop offset="0.6" stop-color="{BG[1]}"/><stop offset="1" stop-color="{BG[2]}"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.8" cy="0.5" r="0.45"><stop offset="0" stop-color="#14b8a6" stop-opacity="0.22"/><stop offset="1" stop-color="#14b8a6" stop-opacity="0"/></radialGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.04"/></pattern>
  </defs>
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#grid)"/>
  <rect width="{W}" height="{H}" fill="url(#glow)"><animate attributeName="opacity" values="0.7;1;0.7" dur="{CYCLE}s" repeatCount="indefinite"/></rect>
  <g>{lines}{circ}</g>
  <g>{"".join(rects)}</g>
  <polyline points="{poly}" fill="none" stroke="{GOLD}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="{L:.0f}" stroke-dashoffset="{L:.0f}">{line_anim}</polyline>
  {"".join(dots)}
  <g text-anchor="end">
    <text x="{W - 36}" y="52" class="kick fade d1">{KICKER}</text>
    <text x="{W - 36}" y="98" class="name fade d2">{TITLE}</text>
    <g class="fade d2"><rect x="{W - 36 - title_w:.0f}" y="110" width="56" height="4" rx="2" fill="{GOLD}" class="shine"/></g>
    <text x="{W - 36}" y="140" class="sub fade d3">{SUBTITLE}</text>
  </g>
  <g class="fade d4">{chipsvg}</g>
</svg>
'''

if __name__ == "__main__":
    import pathlib
    out = pathlib.Path(__file__).resolve().parent.parent / "assets" / "banner.svg"
    out.write_text(svg, encoding="utf-8")
    print(f"wrote {out}")
