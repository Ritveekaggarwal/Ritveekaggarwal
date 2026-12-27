#!/usr/bin/env python3
"""Render self-contained SVG panels for the GitHub profile README."""

from __future__ import annotations

import argparse
import html
import json
import math
import re
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
USER = "Ritveekaggarwal"


def write_svg(name: str, body: str) -> None:
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / name).write_text(body + "\n", encoding="utf-8")


def panel_start(height: int, title: str, description: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{height}" '
        f'viewBox="0 0 1200 {height}" role="img" aria-labelledby="title desc">'
        f'<title id="title">{html.escape(title)}</title>'
        f'<desc id="desc">{html.escape(description)}</desc>'
        '<defs>'
        '<linearGradient id="bg" x2="1" y2="1"><stop stop-color="#0a1022"/>'
        '<stop offset="1" stop-color="#142b42"/></linearGradient>'
        '<pattern id="mesh" width="32" height="32" patternUnits="userSpaceOnUse">'
        '<path d="M32 0H0V32" fill="none" stroke="#7093ad" stroke-opacity=".1"/></pattern>'
        '</defs>'
        f'<rect width="1200" height="{height}" rx="22" fill="url(#bg)"/>'
        f'<rect width="1200" height="{height}" rx="22" fill="url(#mesh)"/>'
    )


def skills() -> None:
    items = [
        ("C++", "C++", "#7ba6ff"),
        ("Java", "J", "#f29a81"),
        ("Python", "PY", "#f4cb71"),
        ("JavaScript", "JS", "#f6dc71"),
        ("TypeScript", "TS", "#78abff"),
        ("React", "⚛", "#7de4f2"),
        ("Next.js", "N", "#f0f4fa"),
        ("Tailwind CSS", "TW", "#67dfe0"),
        ("HTML + CSS", "</>", "#f7a47d"),
        ("Node.js", "N", "#9ae08e"),
        ("Express", "EX", "#d5e1ec"),
        ("FastAPI", "F", "#70e1c9"),
        ("REST APIs", "API", "#86ccff"),
        ("MongoDB", "M", "#8fe0a5"),
        ("PostgreSQL", "P", "#91b4ff"),
        ("MySQL", "SQL", "#7fc9df"),
        ("Azure SQL", "DB", "#a9b0ff"),
        ("Azure", "A", "#7ac7f8"),
        ("Git", "G", "#ff9b81"),
        ("Postman", "PM", "#ffad73"),
        ("Swagger", "SW", "#a3e685"),
        ("Computer vision", "CV", "#89e8df"),
        ("Deep learning", "DL", "#b2b8ff"),
        ("Generative AI", "AI", "#f0b695"),
    ]
    parts = [
        panel_start(780, "AI and full-stack technology toolkit", "Twenty-four technologies with large separated icons in a science fiction control panel."),
        '<text x="35" y="45" fill="#6ee7d2" font-family="Arial,sans-serif" '
        'font-size="19" font-weight="700" letter-spacing="4">AI + FULL-STACK TOOLKIT // 24 MODULES</text>',
        '<path d="M35 63H1165" stroke="#41687c" stroke-width="2"/>',
    ]
    for index, (label, mark, color) in enumerate(items):
        col, row = index % 3, index // 3
        x, y = 32 + col * 385, 82 + row * 84
        parts.extend(
            [
                f'<rect x="{x}" y="{y}" width="365" height="72" rx="13" '
                'fill="#14283c" stroke="#3b6178" stroke-width="1.5"/>',
                f'<rect x="{x+11}" y="{y+11}" width="50" height="50" rx="12" '
                f'fill="#1c3c50" stroke="{color}" stroke-width="2"/>',
                f'<text x="{x+36}" y="{y+43}" text-anchor="middle" fill="{color}" '
                f'font-family="Arial,sans-serif" font-size="{15 if len(mark)>2 else 23}" '
                f'font-weight="700">{html.escape(mark)}</text>',
                f'<text x="{x+78}" y="{y+44}" fill="#eef6ff" font-family="Arial,sans-serif" '
                f'font-size="24" font-weight="700">{html.escape(label)}</text>',
                f'<path d="M{x+343} {y+18}v18" stroke="{color}" stroke-width="3" opacity=".7"/>',
                f'<circle cx="{x+344}" cy="{y+52}" r="3" fill="{color}"/>',
            ]
        )
    parts.append('</svg>')
    write_svg("skills.svg", "".join(parts))


def ai_lab() -> None:
    parts = [
        panel_start(370, "AI lab tools and focus areas", "Large sci-fi tool cards for Claude, GPT and Antigravity, with dotted orbital symbols and four applied AI focus areas."),
        '<text x="35" y="45" fill="#b9a7ff" font-family="Arial,sans-serif" '
        'font-size="19" font-weight="700" letter-spacing="4">AI LAB // CREATIVE SYSTEMS</text>',
        '<path d="M35 63H1165" stroke="#5b507e" stroke-width="2"/>',
    ]
    tools = [
        ("Claude", "C", "#f5a987"),
        ("GPT", "G", "#6ee7d2"),
        ("Antigravity", "A", "#a6a8ff"),
    ]
    for index, (label, _mark, color) in enumerate(tools):
        x, y = 35 + index * 383, 84
        cx, cy = x + 69, y + 81
        parts.extend(
            [
                f'<rect x="{x}" y="{y}" width="360" height="168" rx="18" '
                'fill="#16253f" stroke="#4c5d89" stroke-width="2"/>',
                f'<circle cx="{cx}" cy="{cy}" r="45" fill="#1e3150" stroke="{color}" stroke-width="2"/>',
                f'<circle cx="{cx}" cy="{cy}" r="31" fill="none" stroke="{color}" stroke-opacity=".35" stroke-width="2"/>',
            ]
        )
        for dot in range(10):
            angle = dot * math.tau / 10 + index * 0.2
            dx = cx + math.cos(angle) * 52
            dy = cy + math.sin(angle) * 52
            parts.append(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="{3 if dot % 3 else 4}" fill="{color}" opacity=".8"/>')
        if index == 0:
            for spoke in range(8):
                angle = spoke * 360 / 8
                parts.append(
                    f'<path d="M0 -9V-27" transform="translate({cx} {cy}) rotate({angle})" '
                    f'stroke="{color}" stroke-width="7" stroke-linecap="round"/>'
                )
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="{color}"/>')
        elif index == 1:
            for angle in (0, 60, 120):
                parts.append(
                    f'<ellipse cx="{cx}" cy="{cy}" rx="30" ry="13" '
                    f'transform="rotate({angle} {cx} {cy})" fill="none" '
                    f'stroke="{color}" stroke-width="4"/>'
                )
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="{color}"/>')
        else:
            parts.extend(
                [
                    f'<path d="M{cx-22} {cy+22}L{cx} {cy-25}L{cx+22} {cy+22}M{cx-11} {cy+5}h22" '
                    f'fill="none" stroke="{color}" stroke-width="6" stroke-linecap="round"/>',
                    f'<ellipse cx="{cx}" cy="{cy}" rx="36" ry="12" '
                    f'transform="rotate(-25 {cx} {cy})" fill="none" stroke="{color}" '
                    'stroke-width="2" opacity=".7"/>',
                ]
            )
        parts.extend(
            [
                f'<text x="{x+132}" y="{y+79}" fill="#f3f6ff" '
                f'font-family="Arial,sans-serif" font-size="31" font-weight="700">{label}</text>',
                f'<text x="{x+132}" y="{y+111}" fill="{color}" '
                f'font-family="Arial,sans-serif" font-size="16" letter-spacing="2">AI TOOL / 0{index+1}</text>',
            ]
        )
    focus = [
        ("Computer vision", "#75dbe0"),
        ("Deep learning", "#a3b4ff"),
        ("Generative AI", "#f4b18b"),
        ("YOLO", "#9fe6bc"),
    ]
    for index, (label, color) in enumerate(focus):
        x = 35 + index * 288
        parts.extend(
            [
                f'<rect x="{x}" y="276" width="271" height="62" rx="10" '
                'fill="#162a42" stroke="#456079"/>',
                f'<circle cx="{x+26}" cy="307" r="10" fill="none" stroke="{color}" stroke-width="2"/>',
                f'<circle cx="{x+26}" cy="307" r="3" fill="{color}"/>',
                f'<text x="{x+47}" y="314" fill="#edf5ff" font-family="Arial,sans-serif" '
                f'font-size="21" font-weight="700">{label}</text>',
            ]
        )
    parts.append('</svg>')
    write_svg("ai-lab.svg", "".join(parts))


class CalendarParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.days: dict[str, int] = {}
        self.ids: dict[str, str] = {}
        self.counts: dict[str, int] = {}
        self.tooltip_for: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs = dict(attrs)
        if tag == "td" and "ContributionCalendar-day" in (attrs.get("class") or ""):
            day, level, element_id = attrs.get("data-date"), attrs.get("data-level"), attrs.get("id")
            if day and level is not None and element_id:
                self.days[day] = int(level)
                self.ids[element_id] = day
        elif tag == "tool-tip" and attrs.get("for") in self.ids:
            self.tooltip_for = attrs["for"]

    def handle_data(self, data: str) -> None:
        if self.tooltip_for:
            match = re.search(r"^(\d+) contributions? on ", data.strip())
            self.counts[self.ids[self.tooltip_for]] = int(match.group(1)) if match else 0

    def handle_endtag(self, tag: str) -> None:
        if tag == "tool-tip":
            self.tooltip_for = None


def calendar() -> tuple[dict[str, int], dict[str, int]]:
    url = f"https://github.com/users/{USER}/contributions"
    request = Request(url, headers={"User-Agent": "Ritveekaggarwal-profile-visual/1.0"})
    with urlopen(request, timeout=25) as response:
        page = response.read().decode("utf-8")
    parser = CalendarParser()
    parser.feed(page)
    if len(parser.days) < 300 or len(parser.counts) < 300:
        raise ValueError("GitHub contribution calendar could not be parsed")
    return parser.days, parser.counts


def stats() -> None:
    days, counts = calendar()
    request = Request(
        f"https://api.github.com/users/{USER}",
        headers={"User-Agent": "Ritveekaggarwal-profile-visual/1.0", "Accept": "application/vnd.github+json"},
    )
    with urlopen(request, timeout=25) as response:
        profile = json.load(response)
    public_repos = int(profile["public_repos"])
    total = sum(counts.values())
    last = max(days)
    cards = [
        ("PUBLIC REPOS", str(public_repos), "#83b6ff", "code repositories"),
        ("PUBLIC CONTRIBUTIONS", str(total), "#7af5d8", "last 365 days"),
        ("FEATURED BUILDS", "04", "#e4afff", "selected projects"),
    ]
    parts = [
        panel_start(240, "GitHub activity cards", f"{public_repos} public repositories, {total} public contributions and four featured builds."),
        '<text x="35" y="45" fill="#6ee7d2" font-family="Arial,sans-serif" '
        'font-size="20" font-weight="700" letter-spacing="4">GITHUB SIGNAL // SNAPSHOT</text>',
    ]
    for index, (label, value, color, detail) in enumerate(cards):
        x = 35 + index * 383
        parts.extend(
            [
                f'<rect x="{x}" y="66" width="360" height="138" rx="15" fill="#172d46" stroke="{color}" stroke-width="2"/>',
                f'<path d="M{x+20} 85h44" stroke="{color}" stroke-width="4"/>',
                f'<text x="{x+20}" y="114" fill="#b8ccdc" font-family="Arial,sans-serif" font-size="16" letter-spacing="2">{label}</text>',
                f'<text x="{x+20}" y="173" fill="{color}" font-family="Arial,sans-serif" font-size="56" font-weight="700">{value}</text>',
                f'<text x="{x+328}" y="177" fill="#9db8c9" text-anchor="end" font-family="Arial,sans-serif" font-size="14">{detail}</text>',
            ]
        )
    parts.append(
        f'<text x="35" y="228" fill="#8daabf" font-family="Arial,sans-serif" font-size="14">PUBLIC DATA · UPDATED {last}</text>'
    )
    parts.append('</svg>')
    write_svg("stats.svg", "".join(parts))


def contributions() -> None:
    days, counts = calendar()
    first = date.fromisoformat(min(days))
    last = date.fromisoformat(max(days))
    total = sum(counts.values())
    parts = [
        panel_start(500, "Public GitHub contribution skyline", f"Large isometric chart of {len(days)} days ending {last.isoformat()} with {total} public contributions."),
        '<text x="35" y="49" fill="#6ee7d2" font-family="Arial,sans-serif" '
        'font-size="24" font-weight="700" letter-spacing="4">CONTRIBUTION SKYLINE / 04</text>',
        f'<text x="35" y="84" fill="#dcecff" font-family="Arial,sans-serif" font-size="20">'
        f'{first.isoformat()} → {last.isoformat()} · PUBLIC ACTIVITY</text>',
        '<rect x="875" y="25" width="290" height="74" rx="12" fill="#1b304a" stroke="#60839a" stroke-width="2"/>',
        '<text x="895" y="51" fill="#8ad9d5" font-family="Arial,sans-serif" font-size="15" letter-spacing="2">CONTRIBUTIONS</text>',
        f'<text x="895" y="83" fill="#f4faff" font-family="Arial,sans-serif" font-size="30" font-weight="700">{total}</text>',
        '<path d="M35 113H1165" stroke="#41687c" stroke-width="2"/>',
        '<path d="M55 240L1043 240L1109 348L121 348Z" fill="#152f44" '
        'stroke="#4c7590" stroke-width="2"/>',
    ]
    for row in range(8):
        x1, y1 = 55 + row * 11, 240 + row * 18
        parts.append(f'<path d="M{x1} {y1}h988" stroke="#74a3b1" stroke-opacity=".18"/>')
    for col in range(0, 53, 4):
        x1 = 55 + col * 19
        parts.append(f'<path d="M{x1} 240l66 108" stroke="#74a3b1" stroke-opacity=".15"/>')
    for dot in range(35):
        x = 55 + (dot * 151) % 1050
        y = 132 + (dot * 71) % 102
        parts.append(f'<circle cx="{x}" cy="{y}" r="{2 if dot % 4 else 3}" fill="#78b6d5" opacity=".25"/>')
    colors = {
        1: ("#7298dc", "#375c9a", "#294774"),
        2: ("#45dbc9", "#279b9c", "#20737f"),
        3: ("#94f6e4", "#46bec2", "#308eaa"),
        4: ("#f0c8ff", "#ae86d7", "#8067b5"),
    }
    # A row is a weekday, and a column is a week in GitHub's calendar.
    for day_string in sorted(days):
        day = date.fromisoformat(day_string)
        offset = (day - first).days
        col, row = divmod(offset, 7)
        x, baseline = 55 + col * 19 + row * 11, 240 + row * 18
        level = max(0, min(days[day_string], 4))
        height = level * 20
        y = baseline - height
        if level == 0:
            parts.append(
                f'<path d="M{x} {baseline}l9 -6 9 6 -9 6z" fill="#233e57" '
                'stroke="#42667d" stroke-width=".8"/>'
            )
            continue
        top, right, front = colors[level]
        parts.extend(
            [
                f'<path d="M{x} {y}l9 -6 9 6 -9 6z" fill="{top}" stroke="#f1ffff" stroke-opacity=".55"/>',
                f'<path d="M{x} {y}l9 6v{height}l-9 -6z" fill="{front}"/>',
                f'<path d="M{x+9} {y+6}l9 -6v{height}l-9 6z" fill="{right}"/>',
            ]
        )
    for index, (label, color) in enumerate(
        [("LOW", colors[1][0]), ("MID", colors[2][0]), ("HIGH", colors[3][0]), ("PEAK", colors[4][0])]
    ):
        x = 55 + index * 146
        parts.append(f'<rect x="{x}" y="396" width="19" height="19" rx="3" fill="{color}"/>')
        parts.append(
            f'<text x="{x+29}" y="412" fill="#b4cede" font-family="Arial,sans-serif" '
            f'font-size="17" font-weight="700">{label}</text>'
        )
    parts.extend(
        [
            '<path d="M35 441H1165" stroke="#41687c" stroke-width="2"/>',
            f'<text x="35" y="477" fill="#a7c1d2" font-family="Arial,sans-serif" font-size="18">'
            f'{len(days)} DAYS / SNAPSHOT {last.isoformat()} / PUBLIC GITHUB CALENDAR</text>',
            '<text x="1149" y="477" text-anchor="end" fill="#6ee7d2" '
            'font-family="Arial,sans-serif" font-size="18">VIEW LIVE ACTIVITY ↗</text>',
            '</svg>',
        ]
    )
    write_svg("contributions-3d.svg", "".join(parts))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skills", action="store_true")
    parser.add_argument("--ai-lab", action="store_true")
    parser.add_argument("--stats", action="store_true")
    parser.add_argument("--contributions", action="store_true")
    args = parser.parse_args()
    if not args.skills and not args.ai_lab and not args.stats and not args.contributions:
        parser.error("choose --skills, --ai-lab, --stats and/or --contributions")
    if args.skills:
        skills()
    if args.ai_lab:
        ai_lab()
    if args.stats:
        stats()
    if args.contributions:
        contributions()


if __name__ == "__main__":
    main()
