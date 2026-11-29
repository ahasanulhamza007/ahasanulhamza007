"""Generate the looping terminal hero SVG: the whole bio, told as shell sessions.

Usage: python3 scripts/hero.py assets/hero.svg
"""
import sys
from xml.sax.saxutils import escape as esc

OUT = sys.argv[1]
BG, PANEL, BORDER = "#0d1117", "#161b22", "#30363d"
TEXT, MUTED = "#e6edf3", "#8b949e"
GREEN, BLUE, AMBER, CYAN, RED = "#7ee787", "#79c0ff", "#ffa657", "#a5d6ff", "#ff7b72"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

W, X0, XC, LH, Y0, CW, FS = 860, 28, 50, 25, 74, 9, 15
TYPE, HOLD, READ_CPS = 0.055, 2.6, 45


def o(*spans):
    return ("out", list(spans))


def B(text, color=TEXT):
    return (text, color, True)


LOGO = [  # pixel-art "AH", drawn beside the banner rows of the ssh login scene
    ".###...#...#",
    "#...#..#...#",
    "#...#..#...#",
    "#####..#####",
    "#...#..#...#",
    "#...#..#...#",
    "#...#..#...#",
]
LOGO_ROWS = (3, 5)  # first and last scene rows the logo sits beside
BANNER_PAD = 19  # characters of space left of the banner text for the logo


def banner(*spans):
    return o((" " * BANNER_PAD, TEXT), *spans)


def motd(k1, v1, k2, v2, v2c=TEXT):
    return o(("  " + k1.ljust(14), AMBER), (v1.ljust(18), TEXT), (k2.ljust(11), AMBER), (v2, v2c))


def opt(flag, text):
    return o(("  " + flag.ljust(17), BLUE), (text, TEXT))


def commit(h, year, msg, head=False):
    spans = [("* ", AMBER), (h + "  ", AMBER), (year + "  ", MUTED), (msg, TEXT)]
    if head:
        spans.append(("  (HEAD -> main)", CYAN))
    return o(*spans)


def pod(name, age="5y"):
    return o((name.ljust(24), TEXT), ("1/1     ", TEXT), ("Running   ", GREEN), (age, MUTED))


def stack(group, items):
    return o((group.ljust(12), AMBER), (items, TEXT))


SCENES = [
    [
        ("cmd", "ssh hamza@dhaka"),
        o(("Welcome to ", TEXT), B("hamza 5.0 LTS", GREEN), (" (Dhaka, Bangladesh · UTC+6)", TEXT)),
        o(("", TEXT)),
        banner(B("Ahasanul Hamza")),
        banner(("Independent Software Engineer", GREEN)),
        banner(("web · mobile · desktop · cloud · AI", CYAN)),
        o(("", TEXT)),
        motd("System load:", "shipping", "Previous:", "Software Engineer @ Fluxit (2022–2026)"),
        motd("Uptime:", "5 years", "Focus:", "cloud systems · APIs · real-time data"),
        motd("Status:", "taking projects", "Contact:", "ahasanulhamza007@gmail.com", GREEN),
        o(("Last login: today from github.com", MUTED)),
    ],
    [
        ("cmd", "man hamza"),
        o(("HAMZA(1)                       User Commands                       HAMZA(1)", MUTED)),
        o(B("NAME")),
        o(("     hamza", GREEN), (" - independent software engineer, 5 years of building software", TEXT)),
        o(B("SYNOPSIS")),
        o(("     hamza ", GREEN), ("[--web] [--mobile] [--desktop] [--cloud] [--ai] ", BLUE), ("<problem>", AMBER)),
        o(B("DESCRIPTION")),
        o(("     Builds web, mobile and desktop applications and the cloud systems", TEXT)),
        o(("     behind them: ", TEXT), ("APIs, integrations and real-time data", GREEN), (" that hold up as", TEXT)),
        o(("     they grow. Keeps the architecture simple, fixes bottlenecks with the", TEXT)),
        o(("     right algorithm, and writes code the next dev can extend.", TEXT)),
    ],
    [
        ("cmd", "hamza --help"),
        o(("Usage: ", MUTED), ("hamza ", GREEN), ("[OPTIONS] ", BLUE), ("<problem>", AMBER)),
        o(("Options:", MUTED)),
        opt("--architecture", "modular, maintainable systems on proven design patterns"),
        opt("--performance", "find the bottleneck, fix it with the right algorithm"),
        opt("--mobile", "Flutter and Kotlin apps for Android phones and Wear OS"),
        opt("--desktop", "Electron and C# desktop apps"),
        opt("--cloud", "AWS, Azure, Docker, Kubernetes, CI/CD pipelines"),
        opt("--ai", "ML models, LLMs with Hugging Face and Ollama"),
        opt("--team", "code reviews, mentoring juniors, agile delivery"),
    ],
    [
        ("cmd", "git log --oneline career"),
        commit("a7c3e91", "2026", "ship client work: cloud systems, APIs, real-time data", head=True),
        commit("5d2b8f0", "2026", "go independent: web, mobile, cloud and AI for clients"),
        commit("3e9a1c4", "2026", "merge: 4 years at Fluxit"),
        commit("91f0d2a", "2022", "join Fluxit as Software Engineer"),
        commit("0b4e7aa", "2021", "init: start shipping software"),
        ("cmd", "uptime"),
        o((" up 5 years", GREEN), (",  load average: ", MUTED), ("web  mobile  cloud", TEXT)),
    ],
    [
        ("cmd", "ls ~/stack/*"),
        stack("languages/", "go python typescript javascript php c# c++ java kotlin dart sql"),
        stack("web/", "react next.js vue node express laravel fastapi django flask"),
        stack("mobile/", "flutter android wear-os"),
        stack("desktop/", "electron c#"),
        stack("data/", "postgresql mysql mongodb dynamodb"),
        stack("cloud/", "aws azure digitalocean linode"),
        stack("devops/", "docker kubernetes github-actions gitlab linux"),
        stack("ai/", "scikit-learn hugging-face ollama"),
    ],
    [
        ("cmd", "kubectl get pods -n hamza"),
        o(("NAME                    READY   STATUS    AGE", MUTED)),
        pod("architecture-7f9c"),
        pod("performance-2d8a"),
        pod("code-review-5b2d"),
        pod("mentoring-3c1a"),
        pod("agile-delivery-9e4f"),
        pod("problem-solving-6b0e"),
    ],
    [
        ("cmd", 'ollama run llama3 "describe hamza in one line"'),
        o(("Builds web, mobile and cloud software that stays simple as it grows.", CYAN)),
        ("cmd", "hamza contact --json"),
        o(("{", MUTED)),
        o(('  "email": ', BLUE), ('"ahasanulhamza007@gmail.com"', GREEN), (",", MUTED)),
        o(('  "location": ', BLUE), ('"Dhaka, Bangladesh"', GREEN), (",", MUTED)),
        o(('  "timezone": ', BLUE), ('"UTC+6"', GREEN)),
        o(("}", MUTED)),
        ("cmd", "git push origin future"),
        o(("✔ ", GREEN), ("deployed", GREEN), ("  ·  thanks for reading", MUTED)),
    ],
]

ROWS = max(len(s) for s in SCENES) + 1
H = Y0 + LH * (ROWS - 1) + 30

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
            t += 0.12
    t += 0.4
    elems.append(("prompt", len(scene), t, None))
    elems.append(("cursor", len(scene), t, None))
    chars = sum(len(s[0].strip()) for kind, val in scene if kind == "out" for s in val)
    end = t + HOLD + chars / READ_CPS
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
    f'<text x="{W/2}" y="23" text-anchor="middle" font-size="13" fill="{MUTED}">hamza@dhaka: ~ — zsh</text>',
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

# pixel logo beside the banner rows of the ssh login scene, shown with the first banner row
start0, end0, elems0 = items[0]
b0 = next(b for kind, row, b, val in elems0 if kind == "out" and row == LOGO_ROWS[0])
PX, GAPPX = 8, 2
lx = X0 + 2 * CW
ly = round((Y0 + LOGO_ROWS[0] * LH - 15 + Y0 + LOGO_ROWS[1] * LH + 5) / 2
           - (len(LOGO) * (PX + GAPPX) - GAPPX) / 2)
pix = "".join(
    f'<rect x="{lx + c*(PX+GAPPX)}" y="{ly + r*(PX+GAPPX)}" width="{PX}" height="{PX}" rx="2.5"/>'
    for r, line in enumerate(LOGO) for c, ch in enumerate(line) if ch == "#")
lw, lh = len(LOGO[0]) * (PX + GAPPX), len(LOGO) * (PX + GAPPX)
defs.append(f'<linearGradient id="lg" gradientUnits="userSpaceOnUse" x1="{lx}" y1="{ly}" x2="{lx+lw}" y2="{ly+lh}">'
            f'<stop offset="0" stop-color="{GREEN}"/><stop offset="1" stop-color="{BLUE}"/></linearGradient>')
parts.append(shown(b0, end0, f'<g fill="url(#lg)">{pix}</g>'))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{MONO}">\n'
       f'<title>Ahasanul Hamza: Independent Software Engineer</title>\n<defs>{"".join(defs)}</defs>\n'
       + "\n".join(parts) + "\n</svg>\n")
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(svg)
longest = max(sum(len(s[0]) for s in val) for sc in SCENES for kind, val in sc if kind == "out")
print(f"loop {T:.0f}s, {len(SCENES)} scenes, height {H}, longest line {longest} chars")
