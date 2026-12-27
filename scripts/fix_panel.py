#!/usr/bin/env python3
"""Draw the "What I fix" panel: assets/fixes.svg and assets/fixes-mobile.svg.

The bug classes and counts are sorted by hand, so the daily workflow does not
touch this panel. To refresh it, edit CLASSES and SNAPSHOT, then run from the
repo root: python3 scripts/fix_panel.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

SNAPSHOT = "DEC 27 2026"
# (merged PRs, bug class, what the fixes do)
CLASSES = [
    (15, "Spec and API compatibility", "Mocks answer like the real OpenAI, Bedrock, Gemini and MCP"),
    (14, "Config, env and URL parsing", "True, CRLF, IPv6 hosts, slashes and numeric limits read right"),
    (13, "Rejecting bad input", "Malformed requests get a clear 400, not a 500 or a guess"),
    (13, "Wrong requests to external APIs", "Filters, args and uploads that were silently wrong now work"),
    (10, "Connections and hangs", "No waiting forever, no false fallbacks, no orphaned kernels"),
    (9, "Text, Unicode and terminal", "Accents, emoji, backspaces, captions, BOMs and non-ASCII paths"),
    (8, "Broken code and wrong math", "Missing imports, dead routes, empty lookups, wrong prices"),
    (8, "Tests, docs and small features", "Regression tests, refactors, examples and small features"),
    (6, "Security and permissions", "Leaked keys, token file modes, host checks, control chars in URLs"),
    (5, "Data loss and unsafe deletes", "Configs, databases and history no longer get wiped"),
    (5, "Making errors visible", "Real errors surface instead of looking like no results"),
    (2, "CI and dependencies", "Broken pipelines back to green"),
]
MOST_ACTIVE = "datalayer · aimock · mcp2cli · gitlab-mcp · adloop"
TOP = max(c for c, _, _ in CLASSES)
ROOT = Path(__file__).resolve().parent.parent

HEAD = """<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
  <title id="t">What I fix: merged upstream pull requests sorted by bug class</title>
  <desc id="d">{desc}</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b1015"/>
      <stop offset="1" stop-color="#0f1a1f"/>
    </linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0H0V24" fill="none" stroke="#16242a" stroke-width="1"/>
    </pattern>
    <radialGradient id="glow" cx="0.1" cy="0.05" r="0.6">
      <stop offset="0" stop-color="#2dd4bf" stop-opacity="0.12"/>
      <stop offset="1" stop-color="#2dd4bf" stop-opacity="0"/>
    </radialGradient>
    <style>
      .mono{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}}
      .sans{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}}
      .dim{{fill:#6b8790}}.txt{{fill:#c9d6da}}.acc{{fill:#2dd4bf}}.hi{{fill:#eef5f6}}
    </style>
  </defs>
  <rect width="{w}" height="{h}" rx="16" fill="url(#bg)"/>
  <rect width="{w}" height="{h}" rx="16" fill="url(#grid)" opacity="0.55"/>
  <rect width="{w}" height="{h}" rx="16" fill="url(#glow)"/>
  <rect x="0.5" y="0.5" width="{w1}" height="{h1}" rx="15.5" fill="none" stroke="#1f3038"/>"""


def bar(x, y, n, unit, top):
    style = 'fill="#2dd4bf" fill-opacity="0.85"' if top else 'fill="#2dd4bf" fill-opacity="0.4"'
    track = max(c for c, _, _ in CLASSES) * unit
    return (f'<rect x="{x}" y="{y}" width="{track}" height="10" rx="5" fill="#13222a"/>'
            f'<rect x="{x}" y="{y}" width="{n * unit}" height="10" rx="5" {style}/>')


def desc():
    parts = "; ".join(f"{n} {name.lower()}" for n, name, _ in CLASSES)
    return escape(f"Snapshot {SNAPSHOT.title()}. Most are quiet bugs: nothing crashes, "
                  f"the tool just does the wrong thing. {parts}.")


def desktop():
    w, row, top = 1200, 46, 190
    h = top + row * len(CLASSES) + 74
    s = [HEAD.format(w=w, h=h, w1=w - 1, h1=h - 1, desc=desc()),
         '  <text x="48" y="52" class="mono" font-size="15"><tspan class="acc">$</tspan>'
         '<tspan class="txt"> git log --merged --author=HeyImBG | sort-by bug-class</tspan></text>',
         f'  <text x="1152" y="52" text-anchor="end" class="mono dim" font-size="12" letter-spacing="2">SNAPSHOT · {SNAPSHOT}</text>',
         '  <text x="46" y="108" class="sans hi" font-size="38" font-weight="800" letter-spacing="-0.5">What I fix</text>',
         '  <text x="48" y="142" class="sans txt" font-size="18">Most are quiet bugs: nothing crashes, the tool just does the wrong thing and nobody notices.</text>',
         '  <line x1="48" y1="166" x2="1152" y2="166" stroke="#1f3038"/>']
    for i, (n, name, what) in enumerate(CLASSES):
        y = top + row * i + 20
        hot = i < 4
        s.append(f'  <text x="92" y="{y}" text-anchor="end" class="mono {"acc" if hot else "txt"}" '
                 f'font-size="22" font-weight="700">{n}</text>')
        s.append(f'  <text x="116" y="{y}" class="sans hi" font-size="17" font-weight="{700 if hot else 600}">{escape(name)}</text>')
        s.append(f'  {bar(420, y - 10, n, min(20, 236 / TOP), hot)}')
        s.append(f'  <text x="672" y="{y}" class="sans dim" font-size="15">{escape(what)}</text>')
        if i < len(CLASSES) - 1:
            s.append(f'  <line x1="48" y1="{y + 18}" x2="1152" y2="{y + 18}" stroke="#16242a"/>')
    fy = h - 34
    s.append(f'  <text x="48" y="{fy}" class="mono dim" font-size="13">mostly MCP servers and AI agent tooling'
             f'<tspan class="acc"> · </tspan>most active: <tspan class="txt">{escape(MOST_ACTIVE)}</tspan></text>')
    s.append('</svg>\n')
    return "\n".join(s)


def mobile():
    w, row, top = 600, 80, 210
    h = top + row * len(CLASSES) + 70
    s = [HEAD.format(w=w, h=h, w1=w - 1, h1=h - 1, desc=desc()),
         '  <text x="32" y="48" class="mono" font-size="15"><tspan class="acc">$</tspan>'
         '<tspan class="txt"> git log --merged | sort-by bug</tspan></text>',
         '  <text x="30" y="106" class="sans hi" font-size="40" font-weight="800" letter-spacing="-0.5">What I fix</text>',
         '  <text x="32" y="142" class="sans txt" font-size="19">Quiet bugs: nothing crashes, the tool</text>',
         '  <text x="32" y="168" class="sans txt" font-size="19">just does the wrong thing.</text>',
         '  <line x1="32" y1="190" x2="568" y2="190" stroke="#1f3038"/>']
    for i, (n, name, what) in enumerate(CLASSES):
        y = top + row * i + 26
        hot = i < 4
        s.append(f'  <text x="66" y="{y}" text-anchor="end" class="mono {"acc" if hot else "txt"}" '
                 f'font-size="24" font-weight="700">{n}</text>')
        s.append(f'  <text x="84" y="{y}" class="sans hi" font-size="19" font-weight="{700 if hot else 600}">{escape(name)}</text>')
        s.append(f'  {bar(84, y + 12, n, min(30, 360 / TOP), hot)}')
        s.append(f'  <text x="84" y="{y + 44}" class="sans dim" font-size="15">{escape(what)}</text>')
    s.append(f'  <text x="32" y="{h - 30}" class="mono dim" font-size="13">snapshot · {SNAPSHOT.lower()}'
             f'<tspan class="acc"> · </tspan>mostly MCP and agent tools</text>')
    s.append('</svg>\n')
    return "\n".join(s)


if __name__ == "__main__":
    (ROOT / "assets" / "fixes.svg").write_text(desktop())
    (ROOT / "assets" / "fixes-mobile.svg").write_text(mobile())
    print("wrote assets/fixes.svg, assets/fixes-mobile.svg")
