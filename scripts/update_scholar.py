"""Refresh only the all-time citation count on Xudong Zhu's public profile."""
import os
import re
from datetime import datetime, timedelta, timezone
from http.client import HTTPException
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen

from bs4 import BeautifulSoup, ParserRejectedMarkup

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


def skip(reason):
    print(f"::warning::Google Scholar: {reason}. Keeping the last verified snapshot.")


def main(path=SNAPSHOT):
    request = Request(PROFILE, headers={"User-Agent": "XudongZhuAcademicSite/1.0 (+https://xdzhu.github.io/)"})
    try:
        with urlopen(request, timeout=30) as response:
            html = response.read().decode("utf-8")
    except HTTPError as error:
        return skip(f"HTTP {error.code}")
    except (OSError, HTTPException, UnicodeError) as error:
        return skip(f"Could not read the profile ({type(error).__name__})")

    try:
        total = citation_total(html)
    except (ValueError, ParserRejectedMarkup):
        return skip("Could not verify the author or all-time citation count")

    # Only failures from Scholar are optional. Local I/O and deployment errors must surface.
    snapshot = path.read_text(encoding="utf-8")
    previous = int(re.search(r"(?m)^citations: ([0-9]+)$", snapshot)[1])
    if abs(total - previous) > max(20, previous * 0.25):
        return skip("Large change in citations requires manual verification")

    today = datetime.now(timezone(timedelta(hours=8))).date()
    path.write_text(
        "# Public Google Scholar profile snapshot. Update the total and date together.\n"
        f'citations: {total}\nas_of: "{today}"\n', encoding="utf-8", newline="\n"
    )
    print(f"Verified {total} citations on {today} (previously {previous})")
    if output := os.environ.get("GITHUB_OUTPUT"):
        with open(output, "a", encoding="utf-8") as stream:
            print("verified=true", file=stream)


if __name__ == "__main__":
    main()
