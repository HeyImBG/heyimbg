#!/usr/bin/env python3
"""Refresh merged-PR counts and the daily chart in README.md and assets/hero*.svg.

Run from the repo root: python3 scripts/update_profile.py
Needs the gh CLI, signed in.
"""
import collections, datetime as dt, hashlib, json, re, subprocess
from pathlib import Path

EXCLUDE = ["-user:HeyImBG", "-repo:dorukmemk/GTUCYBER", "-repo:dorukmemk/GTU-DPS",
           "-repo:ahmedeaygoren/NemesIIS-RCE-PoC"]
ROOT = Path(__file__).resolve().parent.parent


def fetch():
    out = subprocess.check_output(
        ["gh", "search", "prs", "--author", "HeyImBG", "--merged", "--limit", "1000",
         "--json", "repository,number,closedAt", "--", *EXCLUDE], text=True)
    return json.loads(out)


def daily(prs):
    days = [dt.date.fromisoformat(p["closedAt"][:10]) for p in prs]
    count = collections.Counter(days)
    day, last, out = min(days), dt.date.today(), []
    while day <= last:
        out.append((day, count[day]))
        day += dt.timedelta(days=1)
    return out


def chart(days, x0, y0, w, h, fs):
    """SVG group: title, one bar per day, values and date labels. (x0, y0) is the top-left."""
    title_h, label_h = fs * 2.2, fs * 1.9
    top, base = y0 + title_h + fs * 1.6, y0 + h - label_h
    peak = max(c for _, c in days) or 1
    slot = w / len(days)
    bw = max(min(slot * 0.62, fs * 5), 2)
    total = sum(c for _, c in days)
    best = max(c for _, c in days)
    vfs = min(fs * 1.25, slot * 0.9)        # value labels shrink with the bars
    show_values = vfs >= fs * 0.75
    step = max(1, -(-int(fs * 4.2) // int(slot)))  # date labels every `step` days, no overlap
    s = [f'<g class="mono">',
         f'<text x="{x0}" y="{y0 + fs}" font-size="{fs}" class="dim" letter-spacing="2">MERGED PRS / DAY</text>',
         f'<text x="{x0 + w}" y="{y0 + fs}" text-anchor="end" font-size="{fs}" class="dim">'
         f'<tspan class="acc">{total}</tspan> total · best day <tspan class="txt">{best}</tspan></text>',
         f'<line x1="{x0}" y1="{base}" x2="{x0 + w}" y2="{base}" stroke="#1f3038"/>']
    for i, (day, c) in enumerate(days):
        cx = x0 + slot * i + slot / 2
        bh = (base - top) * c / peak
        today = i == len(days) - 1
        style = ('fill="#2dd4bf" fill-opacity="0.18" stroke="#2dd4bf" stroke-dasharray="4 3"'
                 if today else 'fill="#2dd4bf" fill-opacity="0.85"')
        if c:
            s.append(f'<rect x="{cx - bw / 2:.1f}" y="{base - bh:.1f}" width="{bw:.1f}" '
                     f'height="{bh:.1f}" rx="{min(3, bw / 3):.1f}" {style}/>')
            if show_values:
                s.append(f'<text x="{cx:.1f}" y="{base - bh - fs * 0.5:.1f}" text-anchor="middle" '
                         f'font-size="{vfs:.0f}" font-weight="700" fill="#eef5f6">{c}</text>')
        if (len(days) - 1 - i) % step == 0:
            label = "today" if today else day.strftime("%b %d").replace(" 0", " ")
            s.append(f'<text x="{cx:.1f}" y="{base + fs * 1.6:.1f}" text-anchor="middle" '
                     f'font-size="{fs}" class="dim">{label}</text>')
    s.append('</g>')
    return "\n    ".join(s)


def sub(path, pattern, repl, text):
    new, n = re.subn(pattern, repl, text)
    if not n:
        raise SystemExit(f"{path.name}: no match for {pattern}")
    return new


def main():
    prs = fetch()
    n, projects = len(prs), len({p["repository"]["nameWithOwner"] for p in prs})
    days = daily(prs)
    layouts = {"hero.svg": (48, 556, 1104, 230, 12), "hero-mobile.svg": (36, 852, 528, 240, 14)}
    for name, box in layouts.items():
        path = ROOT / "assets" / name
        t = path.read_text()
        t = sub(path, r'(id="n-prs"[^>]*>)\d+<', rf"\g<1>{n}<", t)
        t = sub(path, r'(id="n-projects"[^>]*>)\d+<', rf"\g<1>{projects}<", t)
        t = sub(path, r"\d+ merged pull requests across \d+",
                f"{n} merged pull requests across {projects}", t)
        t = sub(path, r"(?s)(<!-- chart:start -->).*?(<!-- chart:end -->)",
                lambda m: f"{m[1]}\n    {chart(days, *box)}\n    {m[2]}", t.replace("\r", ""))
        path.write_text(t)
    readme = ROOT / "README.md"
    t = readme.read_text()
    for name in layouts:  # cache-bust: GitHub's image proxy keeps old SVGs otherwise
        v = hashlib.sha1((ROOT / "assets" / name).read_bytes()).hexdigest()[:8]
        t = sub(readme, rf'assets/{re.escape(name)}(\?v=\w+)?"', f'assets/{name}?v={v}"', t)
    t = sub(readme, r"Merged_PRs-\d+", f"Merged_PRs-{n}", t)
    t = sub(readme, r"\d+ merged pull requests across \d+",
            f"{n} merged pull requests across {projects}", t)
    readme.write_text(t)
    print(f"{n} PRs / {projects} projects;", ", ".join(f"{d:%b %d}: {c}" for d, c in days if c))


if __name__ == "__main__":
    main()
