"""Refresh only the all-time citation count on Xudong Zhu's public profile."""
import os
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen

from bs4 import BeautifulSoup

AUTHOR = "JcgLVdUAAAAJ"
PROFILE = f"https://scholar.google.com/citations?user={AUTHOR}&hl=en"
SNAPSHOT = Path(__file__).resolve().parents[1] / "data/scholar.yaml"


def citation_total(html):
    page = BeautifulSoup(html, "html.parser")
    canonical = page.select_one('link[rel="canonical"][href]')
    name = page.select_one("#gsc_prf_in")
    if not canonical or parse_qs(urlsplit(canonical["href"]).query).get("user") != [AUTHOR]:
        raise ValueError("Missing or unexpected Scholar profile ID")
    if not name or not name.get_text(strip=True).startswith("Xudong Zhu"):
        raise ValueError("Unexpected author name")

    headers = page.select("#gsc_rsb_st thead th")
    rows = [row.select("td") for row in page.select("#gsc_rsb_st tbody tr")]
    matches = [cells for cells in rows if cells and cells[0].get_text(strip=True) == "Citations"]
    if len(headers) < 2 or headers[1].get_text(strip=True) != "All" or len(matches) != 1:
        raise ValueError("Cannot identify the all-time Citations column")
    cells = matches[0]
    if len(cells) != len(headers):
        raise ValueError("Incomplete citation row")
    value = cells[1].get_text(strip=True)
    if not re.fullmatch(r"[1-9][0-9]{0,8}", value):
        raise ValueError("Invalid citation count")
    return int(value)


def update(html, path=SNAPSHOT):
    total = citation_total(html)
    today = datetime.now(timezone(timedelta(hours=8))).date()
    snapshot = path.read_text(encoding="utf-8")
    previous = int(re.search(r"(?m)^citations: ([0-9]+)$", snapshot)[1])
    if abs(total - previous) > max(20, previous * 0.25):
        raise ValueError("Large change in citations. Verify the profile manually.")
    path.write_text(
        "# Public Google Scholar profile snapshot. Update the total and date together.\n"
        f'citations: {total}\nas_of: "{today}"\n', encoding="utf-8", newline="\n"
    )
    print(f"Verified {total} citations on {today} (previously {previous})")


def main():
    request = Request(PROFILE, headers={"User-Agent": "XudongZhuAcademicSite/1.0 (+https://xdzhu.github.io/)"})
    try:
        with urlopen(request, timeout=30) as response:
            html = response.read().decode("utf-8")
    except HTTPError as error:
        if error.code != 403:
            raise
        print("::warning::Google Scholar returned HTTP 403. Keeping the last verified snapshot.")
        return

    update(html)
    if output := os.environ.get("GITHUB_OUTPUT"):
        with open(output, "a", encoding="utf-8") as stream:
            print("verified=true", file=stream)


if __name__ == "__main__":
    main()
