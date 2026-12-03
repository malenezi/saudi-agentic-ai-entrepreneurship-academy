#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Record the repository's GitHub traffic in impact/, because GitHub keeps only the last 14 days.

    python3 tools/record_traffic.py              fetch with the GitHub CLI (gh) and update the files
    python3 tools/record_traffic.py --from DIR   read views.json, clones.json, referrers.json from DIR instead

Level 1 (reach) of the impact model (ecosystem/impact-model.md). Writes two files:

    impact/traffic.csv     one row per day: date, views, unique_views, clones, unique_clones
    impact/referrers.csv   one block per recording: recorded_on, referrer, views_14d, uniques_14d

Days already recorded are kept; a day seen again takes the newer figure, since GitHub's count for the
current day is still growing. The traffic API needs push access to the repository, so the owner (or a
session acting for the owner) runs this at least every two weeks. GitHub counts the owner's own visits,
and "unique" means unique per day: these are reach signals, never users. Standard library only.
"""
import argparse
import csv
import datetime
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO = "malenezi/saudi-agentic-ai-entrepreneurship-academy"
DAILY = ROOT / "impact" / "traffic.csv"
REFERRERS = ROOT / "impact" / "referrers.csv"
DAILY_FIELDS = ["date", "views", "unique_views", "clones", "unique_clones"]
REF_FIELDS = ["recorded_on", "referrer", "views_14d", "uniques_14d"]


def fetch(source):
    """Return (views, clones, referrers) as the API gives them, from gh or from saved JSON files."""
    out = []
    for name, path in (("views", "traffic/views"), ("clones", "traffic/clones"), ("referrers", "traffic/popular/referrers")):
        if source:
            out.append(json.loads((pathlib.Path(source) / (name + ".json")).read_text(encoding="utf-8")))
        else:
            result = subprocess.run(["gh", "api", "repos/%s/%s" % (REPO, path)], capture_output=True, text=True)
            if result.returncode != 0:
                raise SystemExit("gh api %s failed (the traffic API needs push access): %s" % (path, result.stderr.strip()))
            out.append(json.loads(result.stdout))
    return out


def merge_daily(rows, views, clones):
    """Merge the API's daily counts into the recorded rows, by date. Newer figures replace older ones."""
    by_date = {r["date"]: dict(r) for r in rows}
    for kind, data in (("views", views), ("clones", clones)):
        for day in data.get(kind, []):
            date = day["timestamp"][:10]
            row = by_date.setdefault(date, {"date": date, "views": "0", "unique_views": "0", "clones": "0", "unique_clones": "0"})
            row[kind] = str(day["count"])
            row["unique_" + kind] = str(day["uniques"])
    return [by_date[d] for d in sorted(by_date)]


def merge_referrers(rows, referrers, recorded_on):
    """Replace any block recorded on the same day, then add today's."""
    kept = [r for r in rows if r["recorded_on"] != recorded_on]
    new = [{"recorded_on": recorded_on, "referrer": r["referrer"], "views_14d": str(r["count"]), "uniques_14d": str(r["uniques"])}
           for r in sorted(referrers, key=lambda r: (-r["count"], r["referrer"]))]
    return kept + new


def read(path):
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--from", dest="source", help="folder with views.json, clones.json and referrers.json")
    p.add_argument("--today", default=datetime.date.today().isoformat(), help="date of this recording (YYYY-MM-DD)")
    args = p.parse_args(argv)
    views, clones, referrers = fetch(args.source)
    daily = merge_daily(read(DAILY), views, clones)
    write(DAILY, DAILY_FIELDS, daily)
    write(REFERRERS, REF_FIELDS, merge_referrers(read(REFERRERS), referrers, args.today))
    total_views = sum(int(r["views"]) for r in daily)
    print("%d day(s) recorded, %s to %s: %d views in all. Last 14 days per GitHub: %d views (%d unique), %d clones (%d unique)."
          % (len(daily), daily[0]["date"] if daily else "-", daily[-1]["date"] if daily else "-", total_views,
             views.get("count", 0), views.get("uniques", 0), clones.get("count", 0), clones.get("uniques", 0)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
