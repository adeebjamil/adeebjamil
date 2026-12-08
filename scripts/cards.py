"""Static olive cards: whoami.svg, stack.svg, demo.svg, thanks.svg
usage: python scripts/cards.py <assets_dir> <skillicons_dir>"""
import base64, os, sys

OUT, ICONS = sys.argv[1], sys.argv[2]
O = dict(bg="#0b0d07", bg2="#151a0e", line="#2a331d", main="#637545", m2="#7a8f57", m3="#97a873",
         m4="#a5b485", soft="#c9d3b4", pale="#dde4cc", dark="#3e4a2b")
FONT = "font-family:'Segoe UI',Ubuntu,'Helvetica Neue',Arial,sans-serif"
MONO = "font-family:Consolas,'JetBrains Mono','Courier New',monospace"
GLOW = ('<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')


def save(name, w, h, body, defs=""):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
           f'<defs>{GLOW}{defs}</defs>{body}</svg>')
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(svg)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ───────────────────────── whoami terminal ─────────────────────────
W, H = 1000, 430
code = [
    [("const ", O["m2"]), ("adeeb", O["pale"]), (" = {", O["main"])],
    [("  location:   ", O["m4"]), ('"Bengaluru, India"', O["soft"]), (",", O["main"])],
    [("  role:       ", O["m4"]), ('"Full-Stack Developer"', O["soft"]), (",", O["main"])],
    [("  focus:      ", O["m4"]), ('["Web Dev", "Clean UI", "Scalable Backends"]', O["soft"]), (",", O["main"])],
    [("  currently:  ", O["m4"]), ('"Shipping production sites for Dubai &amp; Saudi"', O["soft"]), (",", O["main"])],
    [("  learning:   ", O["m4"]), ('"Advanced Next.js · System Design"', O["soft"]), (",", O["main"])],
    [("  askMeAbout: ", O["m4"]), ('["React", "Next.js", "Node.js", "Tailwind"]', O["soft"]), (",", O["main"])],
    [("  mindset:    ", O["m4"]), ('"Curious. Consistent. Always shipping."', O["soft"]), (",", O["main"])],
    [("  reachMe:    ", O["m4"]), ('"adeebjamil@gmail.com"', O["soft"]), (",", O["main"])],
    [("};", O["main"])],
]
b = f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="{O["bg"]}" stroke="{O["main"]}" stroke-opacity=".7"/>'
b += f'<path d="M1,15 Q1,1 15,1 H{W-15} Q{W-1},1 {W-1},15 V44 H1 Z" fill="{O["bg2"]}"/>'
b += f'<line x1="1" y1="44" x2="{W-1}" y2="44" stroke="{O["line"]}"/>'
for i, c in enumerate([O["main"], O["m2"], O["m3"]]):
    b += f'<circle cx="{24+i*22}" cy="23" r="6.5" fill="{c}"/>'
b += f'<text x="{W/2-120}" y="28" style="{MONO};font-size:13px" fill="{O["m3"]}">adeeb@github: ~/whoami</text>'
b += f'<text x="24" y="78" style="{MONO};font-size:15px"><tspan fill="{O["m3"]}">❯</tspan><tspan fill="{O["pale"]}"> cat whoami.js</tspan></text>'
for i, parts in enumerate(code):
    y = 112 + i * 26
    t0 = 0.4 + i * 0.25
    spans = "".join(f'<tspan fill="{c}">{s}</tspan>' for s, c in parts)
    b += (f'<text x="24" y="{y}" style="{MONO};font-size:15px;white-space:pre" xml:space="preserve" opacity="0">{spans}'
          f'<set attributeName="opacity" to="1" begin="{t0:.2f}s" fill="freeze"/></text>')
yq = 112 + len(code) * 26 + 22
b += (f'<rect x="24" y="{yq-17}" width="3" height="24" fill="{O["main"]}"/>'
      f'<text x="38" y="{yq}" style="{FONT};font-size:15px;font-style:italic" fill="{O["soft"]}" opacity="0">'
      f'I build elegant, functional digital experiences, driven by curiosity and the urge to ship things that matter.'
      f'<set attributeName="opacity" to="1" begin="3.2s" fill="freeze"/></text>')
b += (f'<rect x="24" y="{yq+14}" width="9" height="17" fill="{O["m3"]}">'
      f'<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>')
# right side: animated orbit emblem
cx, cy = 860, 200
b += f'<circle cx="{cx}" cy="{cy}" r="78" fill="{O["main"]}" opacity=".12" filter="url(#glow)"><animate attributeName="r" values="70;84;70" dur="4s" repeatCount="indefinite"/></circle>'
for rx, ry, dur, rot in [(95, 30, 9, -20), (95, 30, 12, 40), (95, 30, 15, 100)]:
    b += (f'<g transform="rotate({rot} {cx} {cy})"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{O["m2"]}" stroke-opacity=".6" stroke-dasharray="4 7">'
          f'<animate attributeName="stroke-dashoffset" values="0;-110" dur="{dur/3:.1f}s" repeatCount="indefinite"/></ellipse>'
          f'<circle r="5" fill="{O["pale"]}" filter="url(#glow)"><animateMotion dur="{dur/2:.1f}s" repeatCount="indefinite" '
          f'path="M{cx-rx},{cy} a{rx},{ry} 0 1,0 {2*rx},0 a{rx},{ry} 0 1,0 -{2*rx},0"/></circle></g>')
b += f'<circle cx="{cx}" cy="{cy}" r="44" fill="{O["bg2"]}" stroke="{O["main"]}" stroke-width="2"/>'
b += f'<text x="{cx}" y="{cy+12}" text-anchor="middle" style="{FONT};font-size:34px;font-weight:800" fill="{O["pale"]}" filter="url(#glow)">AJ</text>'
b += f'<text x="{cx}" y="{cy+130}" text-anchor="middle" style="{MONO};font-size:13px" fill="{O["m3"]}">status: <tspan fill="{O["pale"]}">always shipping</tspan></text>'
b += (f'<circle cx="{cx-92}" cy="{cy+126}" r="4" fill="{O["m3"]}"><animate attributeName="opacity" values="1;.2;1" dur="1.5s" repeatCount="indefinite"/></circle>')
save("whoami.svg", W, H, b)

# ───────────────────────── tech stack ─────────────────────────
rows = [("fe", "Frontend", 11), ("be", "Backend", 7), ("la", "Languages", 6), ("to", "Tools", 7)]
IH, RH, LW = 46, 70, 170
W, H = 1000, 60 + RH * len(rows) + 10
tint = ('<filter id="olive" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values="0"/>'
        '<feComponentTransfer><feFuncR type="table" tableValues="0.06 0.39 0.87"/>'
        '<feFuncG type="table" tableValues="0.07 0.46 0.89"/><feFuncB type="table" tableValues="0.04 0.27 0.80"/>'
        '</feComponentTransfer></filter>')
b = f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="{O["bg"]}" stroke="{O["main"]}" stroke-opacity=".7"/>'
b += f'<text x="30" y="38" style="{FONT};font-size:18px;font-weight:700" fill="{O["main"]}">Tech Stack</text>'
b += f'<text x="{W-30}" y="38" text-anchor="end" style="{MONO};font-size:12px" fill="{O["m2"]}">$ stack --list</text>'
for i, (key, label, n) in enumerate(rows):
    y = 60 + i * RH
    data = base64.b64encode(open(os.path.join(ICONS, f"si_{key}.svg"), "rb").read()).decode()
    iw = (n * 300 - 44) * IH / 256
    b += f'<line x1="20" y1="{y}" x2="{W-20}" y2="{y}" stroke="{O["line"]}"/>'
    b += f'<rect x="30" y="{y+RH/2-16}" width="{LW-50}" height="32" rx="16" fill="{O["main"]}" fill-opacity=".14" stroke="{O["main"]}"/>'
    b += f'<text x="{30+(LW-50)/2}" y="{y+RH/2+5}" text-anchor="middle" style="{FONT};font-size:14px;font-weight:600" fill="{O["soft"]}">{label}</text>'
    b += (f'<image x="{LW}" y="{y+(RH-IH)/2}" width="{iw:.1f}" height="{IH}" href="data:image/svg+xml;base64,{data}" filter="url(#olive)">'
          f'<animate attributeName="opacity" values=".75;1;.75" dur="3s" begin="{i*.5}s" repeatCount="indefinite"/></image>')
# shimmer sweep
b += (f'<rect x="-200" y="50" width="120" height="{H-60}" fill="url(#shine)" opacity=".5">'
      f'<animate attributeName="x" values="-200;{W+100}" dur="5s" repeatCount="indefinite"/></rect>')
shine = (f'<linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="{O["pale"]}" stop-opacity="0"/>'
         f'<stop offset=".5" stop-color="{O["pale"]}" stop-opacity=".18"/><stop offset="1" stop-color="{O["pale"]}" stop-opacity="0"/></linearGradient>')
save("stack.svg", W, H, b, tint + shine)

# ───────────────────────── demo video player ─────────────────────────
W, H = 1000, 420
b = f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="{O["bg"]}" stroke="{O["main"]}" stroke-opacity=".7"/>'
# fake browser bar
b += f'<rect x="20" y="20" width="{W-40}" height="34" rx="10" fill="{O["bg2"]}"/>'
for i, c in enumerate([O["main"], O["m2"], O["m3"]]):
    b += f'<circle cx="{42+i*20}" cy="37" r="6" fill="{c}"/>'
b += f'<rect x="120" y="27" width="{W-260}" height="20" rx="10" fill="{O["bg"]}"/><text x="136" y="41" style="{MONO};font-size:12px" fill="{O["m3"]}">portfolio-adeeb.vercel.app</text>'
# screen with moving "UI" blocks
b += f'<rect x="20" y="64" width="{W-40}" height="290" rx="10" fill="{O["bg2"]}"/>'
b += f'<g opacity=".55"><rect x="50" y="94" width="260" height="22" rx="6" fill="{O["main"]}"/><rect x="50" y="128" width="380" height="12" rx="6" fill="{O["dark"]}"/><rect x="50" y="150" width="330" height="12" rx="6" fill="{O["dark"]}"/>'
b += f'<rect x="50" y="182" width="110" height="34" rx="17" fill="{O["m2"]}"/><rect x="172" y="182" width="110" height="34" rx="17" fill="none" stroke="{O["m2"]}"/></g>'
for k in range(3):
    x = 560 + k * 130
    b += (f'<rect x="{x}" y="100" width="110" height="150" rx="10" fill="{O["dark"]}" opacity=".7">'
          f'<animate attributeName="y" values="100;88;100" dur="{3+k*.6:.1f}s" repeatCount="indefinite"/></rect>')
# play button
b += (f'<circle cx="{W/2}" cy="210" r="56" fill="{O["main"]}" opacity=".25"><animate attributeName="r" values="46;66;46" dur="2s" repeatCount="indefinite"/>'
      f'<animate attributeName="opacity" values=".4;0;.4" dur="2s" repeatCount="indefinite"/></circle>')
b += f'<circle cx="{W/2}" cy="210" r="42" fill="{O["main"]}" filter="url(#glow)"/>'
b += f'<path d="M{W/2-12},190 L{W/2+20},210 L{W/2-12},230 Z" fill="{O["pale"]}"/>'
# controls
b += f'<rect x="40" y="374" width="{W-80}" height="6" rx="3" fill="{O["line"]}"/>'
b += (f'<rect x="40" y="374" width="0" height="6" rx="3" fill="{O["m3"]}"><animate attributeName="width" values="0;{W-80}" dur="12s" repeatCount="indefinite"/></rect>')
b += f'<text x="40" y="404" style="{MONO};font-size:13px" fill="{O["m3"]}">▶  Watch the demo</text>'
b += f'<text x="{W-40}" y="404" text-anchor="end" style="{MONO};font-size:13px" fill="{O["m2"]}">HD · 1080p</text>'
save("demo.svg", W, H, b)

# ───────────────────────── thanks footer ─────────────────────────
W, H = 1000, 150
b = ""
msg = "THANKS FOR VISITING"
for i, ch in enumerate(msg):
    x = W / 2 - len(msg) * 17 + i * 34 + 17
    b += (f'<text x="{x:.0f}" y="80" text-anchor="middle" style="{FONT};font-size:38px;font-weight:900" fill="{O["m3"] if i % 2 else O["pale"]}">'
          f'{esc(ch)}<animate attributeName="y" values="80;66;80;80" keyTimes="0;.15;.3;1" dur="3s" begin="{i*0.08:.2f}s" repeatCount="indefinite"/></text>')
b += f'<text x="{W/2}" y="120" text-anchor="middle" style="{MONO};font-size:15px" fill="{O["m2"]}">✦ Star a repo or say hi · adeebjamil@gmail.com</text>'
save("thanks.svg", W, H, b)
# ───────────────────────── section headings ─────────────────────────
for slug, cmd in [("whoami", "whoami"), ("stack", "stack --list"), ("stats", "git stats"),
                  ("demo", "demo --watch"), ("snake", "snake --eat-contributions")]:
    W, H = 1000, 56
    b = (f'<circle cx="18" cy="26" r="7" fill="{O["m3"]}"/><circle cx="18" cy="26" r="7" fill="none" stroke="{O["m3"]}">'
         f'<animate attributeName="r" values="7;15" dur="1.8s" repeatCount="indefinite"/>'
         f'<animate attributeName="opacity" values="1;0" dur="1.8s" repeatCount="indefinite"/></circle>')
    tw = 30 + (len(cmd) + 2) * 12.8
    b += f'<rect x="38" y="8" width="{tw:.0f}" height="36" rx="8" fill="{O["bg2"]}" stroke="{O["dark"]}"/>'
    b += (f'<text x="50" y="33" style="{MONO};font-size:21px;font-weight:700"><tspan fill="{O["m3"]}">&gt; </tspan>'
          f'<tspan fill="{O["pale"]}">{esc(cmd)}</tspan></text>')
    b += (f'<rect x="{38+tw+8:.0f}" y="15" width="11" height="22" fill="{O["m3"]}">'
          f'<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>')
    b += f'<line x1="0" y1="54" x2="{W}" y2="54" stroke="{O["main"]}" stroke-opacity=".35"/>'
    b += (f'<line x1="0" y1="54" x2="160" y2="54" stroke="{O["m3"]}" stroke-width="2" filter="url(#glow)">'
          f'<animateTransform attributeName="transform" type="translate" values="-160 0;{W} 0" dur="4s" repeatCount="indefinite"/></line>')
    save(f"h_{slug}.svg", W, H, b)
print("ok")
