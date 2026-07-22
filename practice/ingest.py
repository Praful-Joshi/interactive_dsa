"""One-time ingestion: fetch every company's problem list from the source repo
and build the Pool. Real network I/O, deliberately outside the tested seam
(see practice/tests/test_pool.py and the buildPool/selectNextProblem seam
agreed for this feature) — run manually to (re)build data/pool.json:

    .venv/bin/python -m practice.ingest
"""

import csv
import io
import json
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from practice.pool import build_pool

REPO = "liquidslr/leetcode-company-wise-problems"
API_ROOT = f"https://api.github.com/repos/{REPO}/contents/"
RAW_ROOT = f"https://raw.githubusercontent.com/{REPO}/main/"
ALL_CSV_FILENAME = "5. All.csv"
OUTPUT_PATH = Path(__file__).parent / "data" / "pool.json"
USER_AGENT = "interactive-dsa-practice-track"


def list_companies() -> list[str]:
    req = urllib.request.Request(API_ROOT, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req) as resp:
        entries = json.load(resp)
    return [entry["name"] for entry in entries if entry["type"] == "dir"]


def fetch_company_rows(company: str) -> list[dict]:
    url = RAW_ROOT + urllib.parse.quote(f"{company}/{ALL_CSV_FILENAME}")
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req) as resp:
            text = resp.read().decode("utf-8")
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return []
        raise
    return list(csv.DictReader(io.StringIO(text)))


def main() -> None:
    companies = list_companies()
    print(f"found {len(companies)} companies")

    raw_rows: list[dict] = []
    for i, company in enumerate(companies, 1):
        raw_rows.extend(fetch_company_rows(company))
        if i % 50 == 0 or i == len(companies):
            print(f"...fetched {i}/{len(companies)} companies ({len(raw_rows)} raw rows so far)")

    pool = build_pool(raw_rows)
    print(f"{len(raw_rows)} raw rows -> {len(pool)} deduplicated pool entries")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_PATH.open("w") as f:
        json.dump([entry.__dict__ for entry in pool], f, indent=2)
    print(f"wrote {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
