"""Generate the custom animated SVGs for the GitHub profile README."""
import os, sys
from xml.sax.saxutils import escape as esc

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

BG, PANEL, BORDER = "#0d1117", "#161b22", "#30363d"
TEXT, MUTED = "#e6edf3", "#8b949e"
GREEN, BLUE, AMBER, RED, CYAN, PURPLE = "#7ee787", "#79c0ff", "#ffa657", "#ff7b72", "#a5d6ff", "#d2a8ff"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"


def write(name, body, w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
           f'font-family="{MONO}">\n{body}\n</svg>\n')
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)


# ---------------------------------------------------------------- services grid
def services():
    tiles = [
        ("WEB APPS", BLUE, "sites, dashboards, SaaS products", ["React · Next.js · Vue", "Node · Laravel · Django · Flask"]),
        ("MOBILE", GREEN, "Android phones and Wear OS", ["Flutter · Kotlin · Dart", "Android · Wear OS"]),
        ("DESKTOP", AMBER, "Windows and cross-platform apps", ["Electron · C#", "TypeScript"]),
        ("CLOUD & DEVOPS", CYAN, "infra, CI/CD and containers", ["AWS · Azure · DigitalOcean", "Docker · Kubernetes · Actions"]),
        ("APIs & DATA", RED, "APIs, integrations, live data", ["Go · FastAPI · Express · REST", "PostgreSQL · MongoDB · DynamoDB"]),
        ("AI / ML", PURPLE, "ML models and LLM features", ["scikit-learn · Hugging Face", "Ollama · local LLMs"]),
    ]
    W, M, GAP, TW, TH, TOP = 860, 24, 16, 260, 116, 50
    STEP = 1.6  # seconds each tile stays lit
    P = STEP * len(tiles)
    H = TOP + 2 * TH + GAP + M
    defs, p = [], [
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>',
        f'<text x="{M}" y="32" font-size="12" fill="{MUTED}" letter-spacing="1">WHAT I BUILD</text>',
        f'<circle cx="{W-M-118}" cy="28" r="4" fill="{GREEN}"><animate attributeName="opacity" values="1;0.25;1" '
        f'dur="2s" repeatCount="indefinite"/></circle>',
        f'<text x="{W-M}" y="32" text-anchor="end" font-size="12" fill="{MUTED}">taking projects</text>',
    ]
    defs.append('<linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">'
                '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.09"/>'
                '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')
    for i, (title, color, desc, tech) in enumerate(tiles):
        x, y = M + (i % 3) * (TW + GAP), TOP + (i // 3) * (TH + GAP)
        p.append(f'<rect x="{x}" y="{y}" width="{TW}" height="{TH}" rx="10" fill="{PANEL}" stroke="{BORDER}"/>')
        # lit state: accent border and tint while this tile's turn lasts, then a shine sweeps across it
        lit = f'begin="{i*STEP:.1f}s" dur="{P:.1f}s" repeatCount="indefinite"'
        p.append(f'<rect x="{x}" y="{y}" width="{TW}" height="{TH}" rx="10" fill="{color}" fill-opacity="0.06" '
                 f'stroke="{color}" stroke-width="1.5" opacity="0"><animate attributeName="opacity" values="0;1;1;0;0" '
                 f'keyTimes="0;0.03;0.15;0.2;1" {lit}/></rect>')
        defs.append(f'<clipPath id="t{i}"><rect x="{x}" y="{y}" width="{TW}" height="{TH}" rx="10"/></clipPath>')
        p.append(f'<rect x="{x-90}" y="{y}" width="90" height="{TH}" fill="url(#shine)" clip-path="url(#t{i})">'
                 f'<animate attributeName="x" values="{x-90};{x+TW};{x+TW}" keyTimes="0;0.1;1" {lit}/></rect>')
        p.append(f'<text x="{x+16}" y="{y+28}" font-size="12.5" font-weight="bold" fill="{color}" '
                 f'letter-spacing="0.5">{esc(title)}</text>')
        p.append(f'<text x="{x+16}" y="{y+52}" font-size="12" fill="{TEXT}">{esc(desc)}</text>')
        for k, line in enumerate(tech):
            p.append(f'<text x="{x+16}" y="{y+78+k*19}" font-size="11.5" fill="{MUTED}">{esc(line)}</text>')
    write("services.svg", f"<defs>{''.join(defs)}</defs>\n" + "\n".join(p), W, H)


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


services(); stack()
print("ok")
