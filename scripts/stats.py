"""Self-hosted red GitHub stats cards: assets/stats.svg, assets/langs.svg, assets/activity.svg"""
import json, os, re, sys, urllib.request
from collections import Counter
from datetime import date, timedelta

USER = "adeebjamil"
OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"
TOKEN = os.environ.get("GITHUB_TOKEN")


def get(url, raw=False):
    h = {"User-Agent": "readme-stats"}
    if TOKEN and "api.github.com" in url:
        h["Authorization"] = f"Bearer {TOKEN}"
    data = urllib.request.urlopen(urllib.request.Request(url, headers=h)).read().decode()
    return data if raw else json.loads(data)


user = get(f"https://api.github.com/users/{USER}")
repos, page = [], 1
while True:
    batch = get(f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}")
    repos += batch
    if len(batch) < 100:
        break
    page += 1
own = [r for r in repos if not r["fork"]]
stars = sum(r["stargazers_count"] for r in own)
forks = sum(r["forks_count"] for r in own)
langs = Counter(r["language"] for r in own if r["language"])

html = get(f"https://github.com/users/{USER}/contributions", raw=True)
days = {}
for m in re.finditer(r'<td[^>]*data-date="([\d-]+)"[^>]*data-level="(\d)"', html):
    days[date.fromisoformat(m.group(1))] = int(m.group(2))
counts = {}
for m in re.finditer(r'<tool-tip[^>]*for="contribution-day-component-[^"]*"[^>]*>([^<]*)</tool-tip>', html):
    pass  # tooltips have no date; derive per-day counts via id mapping below
id2date = {m.group(2): date.fromisoformat(m.group(1)) for m in
           re.finditer(r'data-date="([\d-]+)"\s+id="(contribution-day-component-[\d-]+)"', html)}
for m in re.finditer(r'for="(contribution-day-component-[\d-]+)"[^>]*>\s*(No|\d+) contribution', html):
    d = id2date.get(m.group(1))
    if d:
        counts[d] = 0 if m.group(2) == "No" else int(m.group(2))
total_m = re.search(r'([\d,]+)\s+contributions?\s+in the last year', html)
total = int(total_m.group(1).replace(",", "")) if total_m else sum(counts.values())

# streaks (based on active days)
active = sorted(d for d, v in (counts or days).items() if v > 0)
longest = cur = 0
prev = None
for d in active:
    cur = cur + 1 if prev and d - prev == timedelta(days=1) else 1
    longest = max(longest, cur)
    prev = d
today = max(days) if days else date.today()
current = 0
d = today if (counts or days).get(today, 0) > 0 else today - timedelta(days=1)
while (counts or days).get(d, 0) > 0:
    current += 1
    d -= timedelta(days=1)

STYLE = """<style>
* { font-family: 'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif; }
.t { font-size: 18px; font-weight: 700; fill: #637545; }
.l { font-size: 14px; fill: #c9d3b4; }
.v { font-size: 14px; font-weight: 700; fill: #ffffff; }
.fade { animation: fade .8s ease both; }
@keyframes fade { from { opacity: .2 } to { opacity: 1 } }
.grow { }

.draw { filter: drop-shadow(0 0 4px #637545); }

.pulse { animation: pulse 2s ease-in-out infinite; }
@keyframes pulse { 0%,100% { opacity: .5 } 50% { opacity: 1 } }
</style>"""
FRAME = '<rect x="1" y="1" width="{w}" height="{h}" rx="12" fill="#0b0d07" stroke="#637545"/>'


def save(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
           f'{STYLE}{FRAME.format(w=w-2, h=h-2)}{body}</svg>')
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(svg)


# ── stats card ──
ICONS = {"star": "★", "repo": "▣", "fork": "⑂", "commit": "◆", "fire": "🔥", "trophy": "🏆", "user": "●"}
rows = [("star", "Total Stars", stars), ("repo", "Public Repos", len(own)), ("commit", "Contributions (1y)", total),
        ("fire", "Current Streak", f"{current} day" + ("" if current == 1 else "s")), ("trophy", "Longest Streak", f"{longest} day" + ("" if longest == 1 else "s")),
        ("user", "Followers", user["followers"])]
body = f'<text x="25" y="38" class="t">{user.get("name") or USER}\'s GitHub Stats</text>'
for i, (ic, label, val) in enumerate(rows):
    y = 72 + i * 26
    body += (f'<g class="fade" style="animation-delay:{.15*i+.2:.2f}s">'
             f'<text x="25" y="{y}" class="l" fill="#7a8f57" style="fill:#7a8f57">{ICONS[ic]}</text>'
             f'<text x="48" y="{y}" class="l">{label}:</text><text x="220" y="{y}" class="v">{val}</text></g>')
# ring with rank-ish score
score = min(100, int(total / 10 + stars * 2 + len(own) / 2))
grade = "A+" if score >= 90 else "A" if score >= 70 else "B+" if score >= 50 else "B"
C = 2 * 3.1416 * 46
body += (f'<g transform="translate(370,110)"><circle r="46" fill="none" stroke="#2a331d" stroke-width="8"/>'
         f'<circle r="46" fill="none" stroke="#637545" stroke-width="8" stroke-linecap="round" transform="rotate(-90)" '
         f'stroke-dasharray="{C:.1f}" stroke-dashoffset="{C*(1-score/100):.1f}"><animate attributeName="stroke-dashoffset" '
         f'from="{C:.1f}" to="{C*(1-score/100):.1f}" dur="1.5s" fill="freeze"/></circle>'
         f'<text y="10" text-anchor="middle" style="font-size:28px;font-weight:800;fill:#fff">{grade}</text></g>')
save("stats.svg", 467, 240, body)

# ── languages card ──
PALETTE = ["#637545", "#86995f", "#9fae7c", "#5a6b3f", "#4a5734", "#c9d3b4", "#37422a", "#b2bf96"]
top = langs.most_common(8)
n = sum(c for _, c in top) or 1
body = '<text x="25" y="38" class="t">Most Used Languages</text>'
x = 25
bar = ""
for i, (lang, c) in enumerate(top):
    w = 300 * c / n
    bar += f'<rect x="{x:.1f}" y="55" width="{w:.1f}" height="10" fill="{PALETTE[i]}"/>'
    x += w
body += f'<clipPath id="bc"><rect x="25" y="55" width="300" height="10" rx="5"/></clipPath><g clip-path="url(#bc)" class="grow">{bar}</g>'
for i, (lang, c) in enumerate(top):
    cx, cy = 25 + (i % 2) * 160, 92 + (i // 2) * 26
    body += (f'<g class="fade" style="animation-delay:{.12*i+.4:.2f}s"><circle cx="{cx+5}" cy="{cy-5}" r="5" fill="{PALETTE[i]}"/>'
             f'<text x="{cx+16}" y="{cy}" class="l">{lang} <tspan class="v" style="font-weight:400;fill:#a5b485">{100*c/n:.1f}%</tspan></text></g>')
save("langs.svg", 350, 200, body)

# ── activity graph (last 31 days) ──
src = counts or days
last = [today - timedelta(days=i) for i in range(30, -1, -1)]
vals = [src.get(d, 0) for d in last]
W, H, L, R, T, B = 1000, 320, 60, 30, 60, 50
mx = max(4, -(-max(vals) // 4) * 4)
px = lambda i: L + i * (W - L - R) / (len(vals) - 1)
py = lambda v: H - B - v * (H - T - B) / mx
line = " ".join(f"{px(i):.1f},{py(v):.1f}" for i, v in enumerate(vals))
area = f"{px(0):.1f},{H-B} {line} {px(len(vals)-1):.1f},{H-B}"
body = f'<text x="{W/2}" y="38" text-anchor="middle" class="t">{user.get("name") or USER}\'s Contribution Graph (last 31 days)</text>'
body += '<defs><linearGradient id="ag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#637545" stop-opacity=".55"/><stop offset="1" stop-color="#637545" stop-opacity="0"/></linearGradient></defs>'
for k in range(5):
    v = mx * k / 4
    y = py(v)
    body += f'<line x1="{L}" y1="{y:.1f}" x2="{W-R}" y2="{y:.1f}" stroke="#2a331d"/><text x="{L-10}" y="{y+4:.1f}" text-anchor="end" class="l" style="font-size:11px">{v:.0f}</text>'
for i, d in enumerate(last):
    if i % 3 == 0:
        body += f'<text x="{px(i):.1f}" y="{H-B+20}" text-anchor="middle" class="l" style="font-size:11px">{d.day}</text>'
body += f'<polygon points="{area}" fill="url(#ag)" class="fade" style="animation-delay:.8s"/>'
body += f'<polyline points="{line}" fill="none" stroke="#637545" stroke-width="2.5" class="draw"/>'
for i, v in enumerate(vals):
    body += f'<circle cx="{px(i):.1f}" cy="{py(v):.1f}" r="3.5" fill="#97a873" class="fade" style="animation-delay:{.05*i+.5:.2f}s"/>'
body += f'<text x="{W/2}" y="{H-8}" text-anchor="middle" class="l" style="font-size:12px">Days</text>'
save("activity.svg", W, H, body)
print(f"stars={stars} repos={len(own)} total={total} streak={current}/{longest} langs={top[:3]} days_with_counts={len(counts)}")
