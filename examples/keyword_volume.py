"""Bulk Google search volume and CPC. Usage: python keyword_volume.py keywords.txt [country]

Writes keywords.csv. Up to 1,000 keywords cost one lookup; keywords without data are free."""
import csv
import os
import sys

from apify_client import ApifyClient

keywords = [l.strip() for l in open(sys.argv[1]) if l.strip()]
country = sys.argv[2] if len(sys.argv) > 2 else "United States"
client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("parsewelldata/google-keyword-planner").call(run_input={
    "mode": "volume", "keywords": keywords, "location": country, "language": "English", "source": "github"})

rows = sorted(client.dataset(run.default_dataset_id).iterate_items(),
              key=lambda r: r.get("searchVolume") or 0, reverse=True)
with open("keywords.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["keyword", "searchVolume", "cpc", "competition", "trendYearPct"])
    for r in rows:
        w.writerow([r.get("keyword"), r.get("searchVolume"), r.get("cpc"), r.get("competition"), r.get("trendYearPct")])
print(f"Saved {len(rows)} keywords to keywords.csv")
