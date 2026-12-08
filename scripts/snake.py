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
EMPTY = "#151a0e"
COLORS = ["#151a0e", "#2f3921", "#4a5734", "#5a6b3f", "#7a8f57"]

# Unpredictable hunt: wander to a random nearby contribution, mixing row/column steps randomly
import random
rng = random.Random()
food = {p for p, v in grid.items() if v > 0}
pos = (rng.randrange(cols), rng.randrange(7))
order = [pos]
def step_to(a, b):
    path, (c, r) = [], a
    while (c, r) != b:
        moves = []
        if c != b[0]: moves.append((c + (1 if b[0] > c else -1), r))
        if r != b[1]: moves.append((c, r + (1 if b[1] > r else -1)))
        if rng.random() < 0.18:  # random detour that keeps it surprising
            dc, dr = rng.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
            if 0 <= c + dc < cols and 0 <= r + dr < 7:
                moves = [(c + dc, r + dr)]
        c, r = rng.choice(moves)
        path.append((c, r))
    return path
while food:
    near = sorted(food, key=lambda p: abs(p[0] - pos[0]) + abs(p[1] - pos[1]) + rng.random() * 6)
    target = rng.choice(near[:3])
    for p in step_to(pos, target):
        order.append(p)
        food.discard(p)
    pos = target
for _ in range(rng.randint(8, 16)):  # victory lap wander
    c, r = order[-1]
    opts = [(c + dc, r + dr) for dc, dr in [(1, 0), (-1, 0), (0, 1), (0, -1)] if 0 <= c + dc < cols and 0 <= r + dr < 7]
    order.append(rng.choice(opts))
first = {}
for i, p in enumerate(order):
    first.setdefault(p, i)
STEP = 0.09
D = len(order) * STEP + 2.0  # seconds incl. pause at end
center = lambda c, r: (PAD + c * (S + G) + S / 2, TOP + r * (S + G) + S / 2)

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
       '<defs><filter id="glow" x="-50%" y="-50%" width="200%" height="200%">'
       '<feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/>'
       '<feMergeNode in="SourceGraphic"/></feMerge></filter></defs>',
       f'<rect width="{W}" height="{H}" rx="12" fill="#0b0d07" stroke="#637545" stroke-opacity=".5"/>']
for (c, r), lvl in sorted(grid.items()):
    i = first.get((c, r), 0)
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
               f'fill="#637545" fill-opacity="{op}" filter="url(#glow)">'
               f'<animateMotion dur="{D:.2f}s" repeatCount="indefinite" begin="-{D - k*STEP*1.0:.2f}s" '
               f'keyPoints="0;1;1" keyTimes="0;{move_frac:.4f};1" calcMode="linear" path="{path}"/></rect>')
out.append("</svg>")
open(OUT, "w", encoding="utf-8").write("\n".join(out))
print("cells", len(grid), "cols", cols, "dur", round(D, 1))
