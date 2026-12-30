"""Collect the opening hooks (first 3 seconds) of many Reels into hooks.csv.

Usage: python hook_research.py links.txt   (one Instagram Reel link per line)"""
import csv
import os
import sys

from apify_client import ApifyClient

urls = [l.strip() for l in open(sys.argv[1]) if l.strip()]
client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("parsewelldata/instagram-reels-transcript").call(
    run_input={"urls": urls, "includeSrt": False, "source": "github"})

rows = [i for i in client.dataset(run.default_dataset_id).iterate_items() if i.get("status") == "ok"]
rows.sort(key=lambda i: i.get("views") or 0, reverse=True)
with open("hooks.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["views", "likes", "author", "hook", "url"])
    for i in rows:
        w.writerow([i.get("views"), i.get("likes"), i.get("author"), i.get("hook"), i["url"]])
print(f"Saved {len(rows)} hooks to hooks.csv, most viewed first")
