"""Transcribe short videos to text. Usage: python transcribe_reels.py URL [URL ...]

Works with Instagram, TikTok and Facebook links (the right tool is picked per link)."""
import os
import sys

from apify_client import ApifyClient

TOOLS = {
    "instagram.com": "parsewelldata/instagram-reels-transcript",
    "tiktok.com": "parsewelldata/tiktok-transcript",
    "facebook.com": "parsewelldata/facebook-video-transcript",
    "fb.watch": "parsewelldata/facebook-video-transcript",
}

client = ApifyClient(os.environ["APIFY_TOKEN"])
groups: dict[str, list[str]] = {}
for url in sys.argv[1:]:
    tool = next((t for host, t in TOOLS.items() if host in url), None)
    if tool:
        groups.setdefault(tool, []).append(url)
    else:
        print(f"Skipping unsupported link: {url}")

for tool, urls in groups.items():
    run = client.actor(tool).call(run_input={"urls": urls, "includeSrt": True})
    for item in client.dataset(run["defaultDatasetId"]).iterate_items():
        print(f"\n== {item['url']} [{item['status']}, {item.get('language')}]")
        print("Hook:", item.get("hook"))
        print(item.get("transcript") or item.get("error"))
        if item.get("srt"):
            name = item["url"].rstrip("/").split("/")[-1] + ".srt"
            with open(name, "w") as f:
                f.write(item["srt"])
            print("Subtitles saved to", name)
