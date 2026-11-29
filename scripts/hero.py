"""Generate the looping terminal hero SVG: several scenes that cycle forever."""
import os, sys
from xml.sax.saxutils import escape as esc

OUT = sys.argv[1]
BG, PANEL, BORDER = "#0d1117", "#161b22", "#30363d"
TEXT, MUTED = "#e6edf3", "#8b949e"
GREEN, BLUE, AMBER, CYAN = "#7ee787", "#79c0ff", "#ffa657", "#a5d6ff"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

W, X0, XC, LH, Y0, CW, FS = 860, 28, 50, 27, 76, 9, 15
TYPE, HOLD = 0.055, 2.8


def o(*spans):
    return ("out", list(spans))


def kv(key, val, kc=AMBER, width=15):
    return o((key.ljust(width), kc), (val, TEXT))


SCENES = [
    [
        ("cmd", "whoami"),
        o(("Ahasanul Hamza", TEXT, True), ("  ·  ", MUTED), ("Independent Software Engineer", GREEN), ("  ·  Dhaka, Bangladesh", MUTED)),
        ("cmd", "cat career.log"),
        o(("2026 → now   ", AMBER), ("Independent Software Engineer", TEXT, True)),
        o(("             designing and shipping web, mobile, cloud and AI solutions for clients", MUTED)),
        o(("2022 → 2026  ", AMBER), ("Software Engineer @ Fluxit", TEXT, True)),
        ("cmd", "echo $FOCUS"),
        o(("cloud systems · APIs · real-time data · ML", GREEN)),
    ],
    [
        ("cmd", "cat about.md"),
        o(("Software engineer with ", TEXT), ("5 years", AMBER, True), (" of experience building web, mobile and", TEXT)),
        o(("desktop applications, and the cloud systems behind them.", TEXT)),
        o(("I care about architecture that stays simple as it grows, and code the next", TEXT)),
        o(("developer can pick up. I review code, mentor juniors and work in agile teams.", TEXT)),
    ],
    [
        ("cmd", "cat expertise.txt"),
        kv("architecture", "modular, maintainable systems built on proven design patterns"),
        kv("performance", "finding bottlenecks, fixing them with the right algorithms"),
        kv("mobile", "Flutter and Kotlin apps for Android phones and Wear OS watches"),
        kv("desktop", "Electron and C# desktop apps"),
        kv("cloud/devops", "AWS, Azure, Docker, Kubernetes, CI/CD pipelines"),
        kv("data & ml", "ML models and real-time data processing in production"),
        kv("teamwork", "code reviews, mentoring, agile delivery"),
    ],
    [
        ("cmd", "cat built.log"),
    ],
    [
        ("cmd", "ls ~/stack"),
        o(("go  python  typescript  javascript  php  c#  kotlin  dart", BLUE)),
        o(("react  next.js  vue  node  laravel  django  fastapi  flutter", CYAN)),
        ("cmd", "docker compose up -d"),
        o(("✔ ", GREEN), ("api        ", TEXT), ("Started", MUTED)),
        o(("✔ ", GREEN), ("worker     ", TEXT), ("Started", MUTED)),
        o(("✔ ", GREEN), ("postgres   ", TEXT), ("Healthy", GREEN)),
    ],
    [
        ("cmd", "kubectl get pods"),
        o(("NAME           READY   STATUS", MUTED)),
        o(("router-5b2d    1/1     ", TEXT), ("Running", GREEN)),
    ],
    [
        ("cmd", 'ollama run llama3 "say hi to visitors"'),
        o(("Hi there! Thanks for stopping by.", TEXT)),
        ("cmd", 'git commit -m "ship it"'),
        o(("[main 3f2a9c1] ship it", MUTED)),
        ("cmd", "cat contact.txt"),
        kv("email", "ahasanulhamza007@gmail.com", GREEN, 8),
        kv("based", "Dhaka, Bangladesh · working worldwide", GREEN, 8),
        ("cmd", "git push"),
        o(("✔ ", GREEN), ("deployed", GREEN), ("  ·  thanks for reading", MUTED)),
    ],
]

ROWS = max(len(s) for s in SCENES) + 1
H = Y0 + LH * (ROWS - 1) + 34

# ---- timeline
items, t = [], 0.0
for scene in SCENES:
    start = t
    t += 0.35
    elems = []
    for row, (kind, val) in enumerate(scene):
        if kind == "cmd":
            if row:
                t += 0.45
            elems.append(("prompt", row, t, None))
            t += 0.25
            elems.append(("cmd", row, t, val))
            t += len(val) * TYPE + 0.3
        else:
            elems.append(("out", row, t, val))
            t += 0.16
    t += 0.4
    elems.append(("prompt", len(scene), t, None))
    elems.append(("cursor", len(scene), t, None))
    chars = sum(len(s[0]) for kind, val in scene if kind == "out" for s in val)
    end = t + HOLD + chars / 45
    items.append((start, end, elems))
    t = end
T = t

defs, parts = [], []
parts.append(f'<rect width="0" height="0"><animate id="L" attributeName="x" values="0;0" dur="{T:.2f}s" begin="0s;L.end"/></rect>')
parts += [
    f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>',
    f'<path d="M0.5 36 V12.5 a12 12 0 0 1 12 -12 H{W-12.5} a12 12 0 0 1 12 12 V36 Z" fill="{PANEL}"/>',
    f'<line x1="0.5" y1="36" x2="{W-0.5}" y2="36" stroke="{BORDER}"/>',
    '<circle cx="22" cy="18" r="6" fill="#ff5f56"/><circle cx="42" cy="18" r="6" fill="#ffbd2e"/><circle cx="62" cy="18" r="6" fill="#27c93f"/>',
    f'<text x="{W/2}" y="23" text-anchor="middle" font-size="13" fill="{MUTED}">hamza@dhaka: ~</text>',
]


def shown(begin, end, inner):
    return (f'<g opacity="0"><set attributeName="opacity" to="1" begin="L.begin+{begin:.2f}s" '
            f'dur="{end-begin:.2f}s"/>{inner}</g>')


cid = 0
for start, end, elems in items:
    for kind, row, b, val in elems:
        y = Y0 + row * LH
        if kind == "prompt":
            parts.append(shown(b, end, f'<text x="{X0}" y="{y}" font-size="{FS}" fill="{GREEN}" font-weight="bold">❯</text>'))
        elif kind == "cmd":
            n, dur = len(val), end - b
            vals = ";".join(str(k * CW) for k in range(n + 1))
            keys = ";".join(f"{k*TYPE/dur:.4f}" for k in range(n + 1))
            defs.append(f'<clipPath id="c{cid}"><rect x="{XC}" y="{y-17}" height="24" width="0">'
                        f'<animate attributeName="width" values="{vals}" keyTimes="{keys}" calcMode="discrete" '
                        f'begin="L.begin+{b:.2f}s" dur="{dur:.2f}s"/></rect></clipPath>')
            parts.append(shown(b, end, f'<text x="{XC}" y="{y}" font-size="{FS}" fill="{TEXT}" textLength="{n*CW}" '
                                        f'lengthAdjust="spacingAndGlyphs" clip-path="url(#c{cid})">{esc(val)}</text>'))
            cid += 1
        elif kind == "out":
            spans = "".join(
                f'<tspan fill="{s[1]}"{" font-weight=\"bold\"" if len(s) > 2 and s[2] else ""}>{esc(s[0])}</tspan>'
                for s in val)
            parts.append(shown(b, end, f'<text x="{X0}" y="{y}" font-size="{FS}" xml:space="preserve">{spans}</text>'))
        else:
            parts.append(f'<rect x="{XC}" y="{y-14}" width="{CW}" height="18" fill="{GREEN}" opacity="0">'
                         f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.1s" '
                         f'begin="L.begin+{b:.2f}s" repeatDur="{end-b:.2f}s"/></rect>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{MONO}">\n'
       f'<title>Ahasanul Hamza: Independent Software Engineer</title>\n<defs>{"".join(defs)}</defs>\n'
       + "\n".join(parts) + "\n</svg>\n")
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(svg)
print(f"loop {T:.1f}s, height {H}, scene ends:", [round(e, 1) for _, e, _ in items])
