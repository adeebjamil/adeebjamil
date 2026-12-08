"""Generate a red-themed animated contribution snake SVG from real GitHub data."""
import re, sys, urllib.request
from datetime import date

USER = "adeebjamil"
OUT = sys.argv[1]

html = urllib.request.urlopen(
    urllib.request.Request(f"https://github.com/users/{USER}/contributions",
                           headers={"User-Agent": "Mozilla/5.0"})).read().decode()
cells = []
for m in re.finditer(r'<td[^>]*data-date="([\d-]+)"[^>]*data-level="(\d)"', html):
    cells.append((date.fromisoformat(m.group(1)), int(m.group(2))))
if not cells:  # attribute order fallback
    for m in re.finditer(r'<td[^>]*data-level="(\d)"[^>]*data-date="([\d-]+)"', html):
        cells.append((date.fromisoformat(m.group(2)), int(m.group(1))))
cells.sort()
start = cells[0][0]
offset = (start.weekday() + 1) % 7  # Sunday = row 0
grid = {}
for d, lvl in cells:
    idx = (d - start).days + offset
    grid[(idx // 7, idx % 7)] = lvl
cols = max(c for c, _ in grid) + 1

S, G, PAD, TOP = 12, 3, 16, 16          # cell size, gap, padding
W = PAD * 2 + cols * (S + G)
H = TOP + 7 * (S + G) + PAD
EMPTY = "#1a0505"
COLORS = ["#1a0505", "#5c0a0a", "#9e0f0f", "#d91414", "#ff3b3b"]

# Boustrophedon path over every column
order = []
for c in range(cols):
    rows = range(7) if c % 2 == 0 else range(6, -1, -1)
    order += [(c, r) for r in rows]
STEP = 0.06
D = len(order) * STEP + 2.0  # seconds incl. pause at end
center = lambda c, r: (PAD + c * (S + G) + S / 2, TOP + r * (S + G) + S / 2)

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
       '<defs><filter id="glow" x="-50%" y="-50%" width="200%" height="200%">'
       '<feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/>'
       '<feMergeNode in="SourceGraphic"/></feMerge></filter></defs>',
       f'<rect width="{W}" height="{H}" rx="12" fill="#0d0000" stroke="#ff1e1e" stroke-opacity=".5"/>']
for i, (c, r) in enumerate(order):
    if (c, r) not in grid:
        continue
    lvl = grid[(c, r)]
    x, y = PAD + c * (S + G), TOP + r * (S + G)
    if lvl == 0:
        out.append(f'<rect x="{x}" y="{y}" width="{S}" height="{S}" rx="3" fill="{EMPTY}"/>')
        continue
    t = i * STEP / D
    t2 = min(t + 0.0005, 0.999)
    out.append(f'<rect x="{x}" y="{y}" width="{S}" height="{S}" rx="3" fill="{COLORS[lvl]}">'
               f'<animate attributeName="fill" dur="{D:.2f}s" repeatCount="indefinite" '
               f'keyTimes="0;{t:.4f};{t2:.4f};1" values="{COLORS[lvl]};{COLORS[lvl]};{EMPTY};{EMPTY}"/></rect>')

pts = [center(c, r) for c, r in order]
path = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
move_frac = len(order) * STEP / D
for k, (size, op) in enumerate([(11, 1), (10, .9), (9, .75), (8, .6), (7, .45), (6, .3)]):
    out.append(f'<rect x="{-size/2}" y="{-size/2}" width="{size}" height="{size}" rx="{size/2.5:.1f}" '
               f'fill="#ff1e1e" fill-opacity="{op}" filter="url(#glow)">'
               f'<animateMotion dur="{D:.2f}s" repeatCount="indefinite" begin="-{D - k*STEP*1.0:.2f}s" '
               f'keyPoints="0;1;1" keyTimes="0;{move_frac:.4f};1" calcMode="linear" path="{path}"/></rect>')
out.append("</svg>")
open(OUT, "w", encoding="utf-8").write("\n".join(out))
print("cells", len(grid), "cols", cols, "dur", round(D, 1))
