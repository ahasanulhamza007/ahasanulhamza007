"""Generate the custom animated SVGs for the GitHub profile README."""
import os, sys
from xml.sax.saxutils import escape as esc

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

BG, PANEL, BORDER = "#0d1117", "#161b22", "#30363d"
TEXT, MUTED = "#e6edf3", "#8b949e"
GREEN, BLUE, AMBER, RED, CYAN = "#7ee787", "#79c0ff", "#ffa657", "#ff7b72", "#a5d6ff"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"


def write(name, body, w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
           f'font-family="{MONO}">\n{body}\n</svg>\n')
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)


# ---------------------------------------------------------------- hero terminal
def hero():
    W, X0, XC, LH, Y0, CW, FS = 860, 28, 50, 27, 76, 9, 15
    TYPE = 0.06
    script = [
        ("cmd", "whoami"),
        ("out", [("Ahasanul Hamza", TEXT, True), ("  ·  ", MUTED, False), ("Independent Software Engineer", GREEN, False)]),
        ("cmd", "cat career.log"),
        ("out", [("2026 → now   ", AMBER, False), ("Independent · web · mobile · desktop · cloud", TEXT, False)]),
        ("out", [("2022 → 2026  ", AMBER, False), ("Software Engineer @ Fluxit", TEXT, False)]),
        ("cmd", "ls ~/stack --top"),
        ("out", [("go  python  typescript  php  c#  kotlin  flutter  react", BLUE, False)]),
        ("cmd", "echo $FOCUS"),
        ("out", [("cloud systems · APIs · real-time data · ML", TEXT, False)]),
        ("end", None),
    ]
    H = Y0 + LH * (len(script) - 1) + 34
    parts = [
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>',
        f'<path d="M0.5 36 V12.5 a12 12 0 0 1 12 -12 H{W-12.5} a12 12 0 0 1 12 12 V36 Z" fill="{PANEL}"/>',
        f'<line x1="0.5" y1="36" x2="{W-0.5}" y2="36" stroke="{BORDER}"/>',
        f'<circle cx="22" cy="18" r="6" fill="#ff5f56"/><circle cx="42" cy="18" r="6" fill="#ffbd2e"/><circle cx="62" cy="18" r="6" fill="#27c93f"/>',
        f'<text x="{W/2}" y="23" text-anchor="middle" font-size="13" fill="{MUTED}">hamza@dhaka: ~</text>',
    ]
    defs = []
    t = 0.5
    for i, (kind, val) in enumerate(script):
        y = Y0 + i * LH
        if kind in ("cmd", "end"):
            begin = "0s" if i == 0 else f"{t:.2f}s"
            vis = "" if i == 0 else 'opacity="0"'
            reveal = "" if i == 0 else f'<set attributeName="opacity" to="1" begin="{begin}" fill="freeze"/>'
            parts.append(f'<g {vis}>{reveal}<text x="{X0}" y="{y}" font-size="{FS}" fill="{GREEN}" font-weight="bold">❯</text></g>')
        if kind == "cmd":
            n = len(val)
            dur = n * TYPE
            vals = ";".join(str(k * CW) for k in range(n + 1))
            keys = ";".join(f"{k/n:.4f}" for k in range(n + 1))
            defs.append(f'<clipPath id="c{i}"><rect x="{XC}" y="{y-17}" height="24" width="0">'
                        f'<animate attributeName="width" values="{vals}" keyTimes="{keys}" calcMode="discrete" '
                        f'begin="{t:.2f}s" dur="{dur:.2f}s" fill="freeze"/></rect></clipPath>')
            parts.append(f'<text x="{XC}" y="{y}" font-size="{FS}" fill="{TEXT}" textLength="{n*CW}" '
                         f'lengthAdjust="spacingAndGlyphs" clip-path="url(#c{i})">{esc(val)}</text>')
            t += dur + 0.3
        elif kind == "out":
            spans = "".join(
                f'<tspan fill="{c}"{" font-weight=\"bold\"" if b else ""}>{esc(s)}</tspan>' for s, c, b in val)
            parts.append(f'<g opacity="0"><set attributeName="opacity" to="1" begin="{t:.2f}s" fill="freeze"/>'
                         f'<text x="{X0}" y="{y}" font-size="{FS}" xml:space="preserve">{spans}</text></g>')
            t += 0.18
            if i + 1 < len(script) and script[i + 1][0] != "out":
                t += 0.45
        else:  # end: blinking cursor
            parts.append(f'<rect x="{XC}" y="{y-14}" width="{CW}" height="18" fill="{GREEN}" opacity="0">'
                         f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.1s" '
                         f'begin="{t:.2f}s" repeatCount="indefinite"/></rect>')
    write("hero.svg", f"<defs>{''.join(defs)}</defs>\n" + "\n".join(parts), W, H)


# ---------------------------------------------------------------- stack card
def stack():
    rows = [
        ("languages", GREEN, ["Go", "Python", "TypeScript", "JavaScript", "PHP", "C#", "C++", "C", "Java", "Kotlin", "Dart", "SQL", "HTML", "CSS", "MATLAB"]),
        ("web", BLUE, ["React", "Next.js", "Vue.js", "Node.js", "Express", "Laravel", "FastAPI", "Django", "Flask"]),
        ("mobile/desktop", AMBER, ["Flutter", "Android", "Wear OS", "Electron", "C# desktop"]),
        ("data", RED, ["PostgreSQL", "MySQL", "MongoDB", "DynamoDB"]),
        ("cloud", CYAN, ["AWS", "Azure", "DigitalOcean", "Linode"]),
        ("devops", GREEN, ["Docker", "Kubernetes", "GitHub Actions", "CI/CD", "Git", "GitHub", "GitLab", "Linux"]),
        ("ai/ml", BLUE, ["scikit-learn", "Hugging Face", "Ollama", "LLMs", "Machine Learning", "Deep Learning"]),
        ("integration", AMBER, ["REST APIs", "Webhooks", "Third-party APIs", "Real-time data"]),
        ("foundations", RED, ["Algorithms", "Data Structures", "System Design", "Design Patterns", "Agile"]),
    ]
    W, LX, CX, RX, CH, GAP, CWID = 860, 26, 152, 838, 26, 8, 7.5
    y, body = 26, []
    for r, (label, color, items) in enumerate(rows):
        g = [f'<text x="{LX}" y="{y+17}" font-size="13" fill="{color}">{esc(label)}</text>']
        x = CX
        for it in items:
            w = len(it) * CWID + 20
            if x + w > RX:
                x, y = CX, y + CH + GAP
            g.append(f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{CH}" rx="6" fill="{PANEL}" stroke="{BORDER}"/>'
                     f'<text x="{x+10}" y="{y+17}" font-size="13" fill="{TEXT}" textLength="{len(it)*CWID:.1f}" '
                     f'lengthAdjust="spacingAndGlyphs">{esc(it)}</text>')
            x += w + GAP
        body.append(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{0.12*r:.2f}s" '
                    f'dur="0.45s" fill="freeze"/>{"".join(g)}</g>')
        y += CH + 16
    H = y + 10
    bg = f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>'
    write("stack.svg", bg + "\n" + "\n".join(body), W, H)


hero(); stack()
print("ok")
