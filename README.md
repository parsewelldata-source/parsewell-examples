# Parsewell data API examples

Copy-paste examples for the Parsewell data tools on Apify: video transcripts, Google keyword data, competitor Google ads and AI search visibility. Each example runs as is with Python 3.9+ or Node 18+.

| Tool | What it returns | Price | Free to try |
| --- | --- | --- | --- |
| [Instagram Reels Transcript](https://apify.com/parsewelldata/instagram-reels-transcript) | Transcript, timestamps, 3-second hook, SRT, post stats | $0.01 / video | First 3 videos |
| [TikTok Transcript](https://apify.com/parsewelldata/tiktok-transcript) | Same, for TikTok | $0.008 / video | First 3 videos |
| [Google Keyword Planner](https://apify.com/parsewelldata/google-keyword-planner) | Search volume, CPC, bids, competition, 4-year history, keyword ideas | ~$0.75 / 1,000 keywords | First lookup + 100 results |
| [Google Ads Transparency Scraper](https://apify.com/parsewelldata/google-ads-transparency-scraper) | Every Google ad a competitor runs, with headline, description and landing page | $1 / 1,000 ads | First 100 ads |
| [AI Visibility Tracker](https://apify.com/parsewelldata/ai-search-visibility-tracker) | What ChatGPT, Gemini, Perplexity and Google AI say about your brand and competitors, with cited sources | $0.008 / answer ($0.015 for Perplexity) | First 10 answers |

## Setup

1. Create a free account at [apify.com](https://apify.com) and copy your API token from Settings → Integrations.
2. `export APIFY_TOKEN=your_token`
3. Python: `pip install "apify-client>=3"` · Node: `npm install apify-client`

## Examples

- [`examples/transcribe_reels.py`](examples/transcribe_reels.py): transcribe Instagram Reels or TikToks to text and SRT
- [`examples/hook_research.py`](examples/hook_research.py): collect the first-3-second hooks of many videos into a CSV
- [`examples/keyword_volume.py`](examples/keyword_volume.py): bulk search volume and CPC for a keyword list, saved to CSV
- [`examples/competitor_ads.py`](examples/competitor_ads.py): a competitor's longest-running Google ads, with ad copy
- [`examples/new_ads_alert.js`](examples/new_ads_alert.js): Node.js daily check for new competitor ads
- [`examples/curl.md`](examples/curl.md): the same calls with plain HTTP, for any language or no-code tool

## n8n templates

- [`n8n/competitor-ads-slack-alert.json`](n8n/competitor-ads-slack-alert.json): post new competitor Google ads to Slack every morning
- [`n8n/instagram-reels-to-google-sheets.json`](n8n/instagram-reels-to-google-sheets.json): transcribe Reel links from a sheet into another tab

Import with Workflows → Import from file. Credential: Query Auth, name `token`, value = your Apify token.

## No code?

Every tool also runs from the Apify web console, exports to CSV, Excel or JSON, and connects to Make, Zapier and n8n.

---

Built by Parsewell. Independent tools, not affiliated with Instagram, TikTok, Meta or Google.
