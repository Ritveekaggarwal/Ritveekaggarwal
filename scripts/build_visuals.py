#!/usr/bin/env python3
"""Render self-contained SVG panels for the GitHub profile README."""

from __future__ import annotations

import argparse
import html
import json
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
    write_svg("skills-ai-fullstack.svg", "".join(parts))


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


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skills", action="store_true")
    parser.add_argument("--stats", action="store_true")
    args = parser.parse_args()
    if not args.skills and not args.stats:
        parser.error("choose --skills and/or --stats")
    if args.skills:
        skills()
    if args.stats:
        stats()


if __name__ == "__main__":
    main()
