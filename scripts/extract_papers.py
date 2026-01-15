#!/usr/bin/env python3
"""
arXiv CS.CV Paper Extractor
Extracts papers from arXiv for a specific date, with title translation support.

Usage:
    python extract_papers.py --date "25 Dec 2025"
    python extract_papers.py --day 25 --month Dec --year 2025

Output format: YYYY-MM-DD.json (e.g., 2025-12-25.json)
"""

import argparse
import json
import re
import subprocess
from datetime import datetime
from html import unescape
from pathlib import Path

WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
MONTHS = [
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
]
MONTH_TO_NUM = {m: f"{i + 1:02d}" for i, m in enumerate(MONTHS)}


def get_weekday(day: int, month: str, year: int) -> str:
    month_num = MONTHS.index(month) + 1
    dt = datetime(year, month_num, day)
    return WEEKDAYS[dt.weekday()]


def download_arxiv_page(output_path: str = "/tmp/arxiv_cs_cv.html") -> str:
    cmd = [
        "curl",
        "-s",
        "https://arxiv.org/list/cs.CV/recent?skip=0&show=2000",
        "-o",
        output_path,
    ]
    subprocess.run(cmd, check=True)
    return output_path


def extract_papers_for_date(html_path: str, day: int, month: str, year: int) -> list:
    with open(html_path, "r", encoding="utf-8") as f:
        html = f.read()

    weekday = get_weekday(day, month, year)
    date_pattern = f"<h3>{weekday}, {day} {month} {year}"

    start_match = re.search(re.escape(date_pattern), html)
    if not start_match:
        print(f"Date not found: {date_pattern}")
        return []

    start_pos = start_match.start()
    remaining = html[start_pos + len(date_pattern) :]
    end_match = re.search(r"<h3>\w+, \d+ \w+ \d{4}", remaining)

    if end_match:
        section = html[start_pos : start_pos + len(date_pattern) + end_match.start()]
    else:
        section = html[start_pos:]

    id_pattern = r'<a href ="/abs/(\d+\.\d+)"'
    title_pattern = r"<div class='list-title mathjax'>(.*?)</div>"

    ids = re.findall(id_pattern, section)
    titles_raw = re.findall(title_pattern, section, re.DOTALL)

    papers = []
    for paper_id, title_html in zip(ids, titles_raw):
        title = re.sub(r"<[^>]+>", "", title_html)
        title = re.sub(r"\s+", " ", title).strip()
        title = unescape(title)
        if title.startswith("Title:"):
            title = title[6:].strip()
        papers.append(
            {
                "id": f"https://arxiv.org/abs/{paper_id}",
                "title_en": title,
                "title_cn": "",
            }
        )

    return papers


def get_output_filename(day: int, month: str, year: int) -> str:
    """Generate filename in YYYY-MM-DD.json format."""
    month_num = MONTH_TO_NUM[month]
    return f"{year}-{month_num}-{day:02d}.json"


def save_papers(papers: list, output_path: Path):
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(papers, f, ensure_ascii=False, indent=2)
    print(f"Saved {len(papers)} papers to {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Extract arXiv CS.CV papers for a specific date"
    )
    parser.add_argument("--day", type=int, required=True, help="Day of month (1-31)")
    parser.add_argument(
        "--month", type=str, required=True, help="Month (Jan, Feb, ..., Dec)"
    )
    parser.add_argument("--year", type=int, default=2025, help="Year (default: 2025)")
    parser.add_argument("--output", type=str, help="Output JSON file path")

    args = parser.parse_args()

    if args.output:
        output_path = Path(args.output).expanduser()
    else:
        filename = get_output_filename(args.day, args.month, args.year)
        output_path = Path.home() / "paper_list" / filename

    print(f"Downloading arXiv CS.CV page...")
    html_path = download_arxiv_page()

    print(f"Extracting papers for {args.day} {args.month} {args.year}...")
    papers = extract_papers_for_date(html_path, args.day, args.month, args.year)

    if papers:
        save_papers(papers, output_path)
        print(f"\nExtracted {len(papers)} papers")
        print("Note: title_cn fields are empty - use Task subagent for translation")
        print("\nTo translate, use Task tool with subagent_type='general':")
        print(
            f"  Task(prompt='Translate titles in {output_path}...', subagent_type='general')"
        )
    else:
        print("No papers found for this date")


if __name__ == "__main__":
    main()
