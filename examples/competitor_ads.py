"""A competitor's longest-running Google ads, with ad copy.

Usage: python competitor_ads.py example.com [US]"""
import os
import sys

from apify_client import ApifyClient

domain = sys.argv[1]
region = sys.argv[2] if len(sys.argv) > 2 else "anywhere"
client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("parsewelldata/google-ads-transparency-scraper").call(run_input={
    "queries": [domain], "region": region, "maxAdsPerQuery": 200, "includeAdText": True, "source": "github"})

ads = [a for a in client.dataset(run.default_dataset_id).iterate_items() if a.get("status") == "ok"]
ads.sort(key=lambda a: a.get("daysShown") or 0, reverse=True)
print(f"{len(ads)} ads found for {domain}. Longest running first:\n")
for a in ads[:20]:
    copy = a.get("headline") or f"({a.get('adTextStatus')})"
    print(f"{a.get('daysShown', '?'):>5} days | {a.get('format'):5} | {copy} | {a.get('displayUrl') or ''}")
