#!/usr/bin/env python3
"""Render self-contained SVG panels for the GitHub profile README."""

from __future__ import annotations

import argparse
import html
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
        ("Python", "PY", "#f4cb71"),
        ("JavaScript", "JS", "#f6dc71"),
        ("TypeScript", "TS", "#78abff"),
        ("React", "⚛", "#7de4f2"),
        ("Next.js", "N", "#f0f4fa"),
        ("Node.js", "N", "#9ae08e"),
        ("FastAPI", "F", "#70e1c9"),
        ("MongoDB", "M", "#8fe0a5"),
        ("PostgreSQL", "P", "#91b4ff"),
        ("Azure", "A", "#7ac7f8"),
        ("Git", "G", "#ff9b81"),
    ]
    parts = [
        panel_start(330, "Ritveek's technical stack", "Twelve technology icons in a science fiction control panel."),
        '<text x="35" y="45" fill="#6ee7d2" font-family="Arial,sans-serif" '
        'font-size="17" font-weight="700" letter-spacing="4">TECH STACK // SYSTEMS ONLINE</text>',
        '<path d="M35 59H1165" stroke="#41687c" stroke-width="2"/>',
    ]
    for index, (label, mark, color) in enumerate(items):
        col, row = index % 4, index // 4
        x, y = 34 + col * 287, 75 + row * 78
        parts.extend(
            [
                f'<rect x="{x}" y="{y}" width="270" height="64" rx="12" '
                'fill="#14283c" stroke="#33576c" stroke-width="1.5"/>',
                f'<path d="M{x+12} {y+14}l15 -8 15 8v24l-15 8 -15 -8z" '
                f'fill="#1b344a" stroke="{color}" stroke-width="1.5"/>',
                f'<text x="{x+27}" y="{y+33}" text-anchor="middle" fill="{color}" '
                f'font-family="Arial,sans-serif" font-size="{13 if len(mark)>2 else 18}" '
                f'font-weight="700">{html.escape(mark)}</text>',
                f'<text x="{x+58}" y="{y+39}" fill="#eef6ff" font-family="Arial,sans-serif" '
                f'font-size="21" font-weight="700">{html.escape(label)}</text>',
                f'<circle cx="{x+250}" cy="{y+15}" r="3" fill="{color}" opacity=".8"/>',
            ]
        )
    parts.append('</svg>')
    write_svg("skills.svg", "".join(parts))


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


def contributions() -> None:
    days, counts = calendar()
    first = date.fromisoformat(min(days))
    last = date.fromisoformat(max(days))
    total = sum(counts.values())
    parts = [
        panel_start(340, "Public GitHub contribution skyline", f"Isometric chart of {len(days)} days ending {last.isoformat()} with {total} public contributions."),
        '<text x="35" y="49" fill="#6ee7d2" font-family="Arial,sans-serif" '
        'font-size="19" font-weight="700" letter-spacing="4">CONTRIBUTION SKYLINE / 03</text>',
        f'<text x="35" y="81" fill="#edf7ff" font-family="Arial,sans-serif" font-size="20">'
        f'{total} public contributions · {first.isoformat()} → {last.isoformat()}</text>',
        '<path d="M35 95H1165" stroke="#41687c" stroke-width="2"/>',
    ]
    colors = {
        1: ("#4fc2b3", "#267b7c", "#1e5b65"),
        2: ("#64dfc7", "#2e9e9b", "#236f7c"),
        3: ("#85ecdb", "#3db7b0", "#2f8299"),
        4: ("#b7f7e9", "#5fc7cc", "#4a91b0"),
    }
    # A row is a weekday, and a column is a week in GitHub's calendar.
    for day_string in sorted(days):
        day = date.fromisoformat(day_string)
        offset = (day - first).days
        col, row = divmod(offset, 7)
        x, baseline = 70 + col * 18 + row * 8, 182 + row * 13
        level = max(0, min(days[day_string], 4))
        y = baseline - level * 11
        if level == 0:
            parts.append(
                f'<path d="M{x} {baseline}l8 -4 8 4 -8 4z" fill="#1d3448" '
                'stroke="#3d5d70" stroke-width=".65"/>'
            )
            continue
        top, right, front = colors[level]
        parts.extend(
            [
                f'<path d="M{x} {y}l8 -4 8 4 -8 4z" fill="{top}" stroke="#c6fff0" stroke-opacity=".35"/>',
                f'<path d="M{x} {y}l8 4v{level*11}l-8 -4z" fill="{front}"/>',
                f'<path d="M{x+8} {y+4}l8 -4v{level*11}l-8 4z" fill="{right}"/>',
            ]
        )
    parts.extend(
        [
            '<path d="M35 292H1165" stroke="#41687c" stroke-width="2"/>',
            f'<text x="35" y="321" fill="#98b6c9" font-family="Arial,sans-serif" font-size="16">'
            f'{len(days)} DAYS / UPDATED {last.isoformat()} / SOURCE: GITHUB PUBLIC CALENDAR</text>',
            '<text x="1149" y="321" text-anchor="end" fill="#6ee7d2" '
            'font-family="Arial,sans-serif" font-size="16">MORE ACTIVITY ↗</text>',
            '</svg>',
        ]
    )
    write_svg("contributions-3d.svg", "".join(parts))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skills", action="store_true")
    parser.add_argument("--contributions", action="store_true")
    args = parser.parse_args()
    if not args.skills and not args.contributions:
        parser.error("choose --skills and/or --contributions")
    if args.skills:
        skills()
    if args.contributions:
        contributions()


if __name__ == "__main__":
    main()
