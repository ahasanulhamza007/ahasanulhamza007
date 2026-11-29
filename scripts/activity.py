#!/usr/bin/env python3
"""Render the GitHub contribution calendar as an animated "signal scan" SVG.

Usage: GITHUB_TOKEN=... python3 scripts/activity.py out/activity.svg
Standard library only, so it runs on a bare GitHub Actions runner.
"""
import datetime
import json
import os
import sys
import urllib.request

LOGIN = os.environ.get("PROFILE_LOGIN", "ahasanulhamza007")
OUT = sys.argv[1] if len(sys.argv) > 1 else "activity.svg"

QUERY = """query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        weeks { contributionDays { date weekday contributionLevel } }
      }
    }
  }
}"""

BG, BORDER, TEXT, MUTED, GREEN = "#0d1117", "#30363d", "#e6edf3", "#8b949e", "#7ee787"
LEVELS = {
    "NONE": "#161b22",
    "FIRST_QUARTILE": "#12372a",
    "SECOND_QUARTILE": "#1f6f4a",
    "THIRD_QUARTILE": "#3fb950",
    "FOURTH_QUARTILE": "#7ee787",
}
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"


def fetch_weeks():
    body = json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={
            "Authorization": f"bearer {os.environ['GITHUB_TOKEN']}",
            "Content-Type": "application/json",
            "User-Agent": "profile-activity-card",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    if "errors" in data:
        sys.exit(f"GraphQL error: {data['errors']}")
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]


def render(weeks):
    W, CELL, STEP, PADL, TOP = 860, 11, 14, 62, 62
    PERIOD, SWEEP = 7.0, 4.5
    cols = len(weeks)
    grid_w = cols * STEP - (STEP - CELL)
    grid_h = 7 * STEP - (STEP - CELL)
    H = TOP + grid_h + 44
    beam_w = 34
    travel = grid_w + beam_w

    css = [
        f".beam{{animation:sweep {PERIOD}s linear infinite}}",
        "@keyframes sweep{"
        "0%{transform:translateX(0);opacity:0}"
        "3%{opacity:1}"
        f"{SWEEP/PERIOD*100:.1f}%{{transform:translateX({travel}px);opacity:1}}"
        f"{SWEEP/PERIOD*100+0.5:.1f}%{{transform:translateX({travel}px);opacity:0}}"
        f"100%{{transform:translateX({travel}px);opacity:0}}}}",
        f".f{{opacity:0;animation:flash {PERIOD}s linear infinite}}",
        "@keyframes flash{0%{opacity:0}2%{opacity:.95}12%{opacity:0}100%{opacity:0}}",
        ".now{animation:pulse 1.6s ease-in-out infinite}",
        "@keyframes pulse{0%,100%{stroke-opacity:.15}50%{stroke-opacity:1}}",
    ]

    p = [
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>',
        f'<text x="24" y="30" font-size="12" fill="{MUTED}" letter-spacing="1">CONTRIBUTION SIGNAL</text>',
        f'<text x="{W-24}" y="30" font-size="11" fill="{MUTED}" text-anchor="end">last 12 months · rescanned daily</text>',
    ]
    for label, wd in (("Mon", 1), ("Wed", 3), ("Fri", 5)):
        p.append(f'<text x="{PADL-10}" y="{TOP + wd*STEP + 9}" font-size="10" fill="{MUTED}" text-anchor="end">{label}</text>')

    prev_month = None
    for c, week in enumerate(weeks):
        first = datetime.date.fromisoformat(week["contributionDays"][0]["date"])
        if first.month != prev_month and c < cols - 2:
            if prev_month is not None or first.day <= 7:
                p.append(f'<text x="{PADL + c*STEP}" y="{TOP-9}" font-size="10" fill="{MUTED}">{first.strftime("%b")}</text>')
            prev_month = first.month

    flashes = []
    last = weeks[-1]["contributionDays"][-1]["date"]
    for c, week in enumerate(weeks):
        x = PADL + c * STEP
        tau = (x + CELL / 2 - (PADL - beam_w / 2)) / travel * SWEEP - 0.02 * PERIOD
        for day in week["contributionDays"]:
            y = TOP + day["weekday"] * STEP
            lvl = day["contributionLevel"]
            p.append(f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="2.5" fill="{LEVELS[lvl]}" '
                     f'stroke="#ffffff" stroke-opacity="0.04"/>')
            if lvl != "NONE":
                flashes.append(f'<rect class="f" style="animation-delay:{tau:.2f}s" x="{x}" y="{y}" width="{CELL}" '
                               f'height="{CELL}" rx="2.5" fill="#eafff0"/>')
            if day["date"] == last:
                p.append(f'<rect class="now" x="{x-2}" y="{y-2}" width="{CELL+4}" height="{CELL+4}" rx="4" '
                         f'fill="none" stroke="{GREEN}" stroke-width="1.5"/>')

    p.append(f'<rect class="beam" x="{PADL - beam_w}" y="{TOP-5}" width="{beam_w}" height="{grid_h+10}" fill="url(#beam)"/>')
    p.extend(flashes)

    lx = W - 24 - 5 * STEP - 30
    ly = TOP + grid_h + 20
    p.append(f'<text x="{lx-8}" y="{ly+9}" font-size="10" fill="{MUTED}" text-anchor="end">less</text>')
    for k, color in enumerate(LEVELS.values()):
        p.append(f'<rect x="{lx + k*STEP}" y="{ly}" width="{CELL}" height="{CELL}" rx="2.5" fill="{color}"/>')
    p.append(f'<text x="{lx + 5*STEP + 4}" y="{ly+9}" font-size="10" fill="{MUTED}">more</text>')

    defs = (f'<defs><linearGradient id="beam" x1="0" x2="1" y1="0" y2="0">'
            f'<stop offset="0" stop-color="{GREEN}" stop-opacity="0"/>'
            f'<stop offset="0.5" stop-color="{GREEN}" stop-opacity="0.38"/>'
            f'<stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></linearGradient></defs>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'font-family="{MONO}">\n<title>Contribution activity for the last 12 months</title>\n'
            f'<style>{"".join(css)}</style>\n{defs}\n' + "\n".join(p) + "\n</svg>\n")


if __name__ == "__main__":
    svg = render(fetch_weeks())
    os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    print(f"wrote {OUT}")
