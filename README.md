# Parsewell data API examples

Copy-paste examples for the Parsewell data tools on Apify: video transcripts, Google keyword data, competitor Google ads and AI search visibility. Each example runs as is with Python 3.11+ or Node 18+.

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
- [`n8n/keyword-gap-content-plan.json`](n8n/keyword-gap-content-plan.json): find the keywords your competitors have and you don't, and keep a scored content plan in Google Sheets
- [`n8n/keyword-volume-google-sheets.json`](n8n/keyword-volume-google-sheets.json): add Google search volume and CPC to a keyword list in Google Sheets
- [`n8n/instagram-reels-to-google-sheets.json`](n8n/instagram-reels-to-google-sheets.json): transcribe Reels from a sheet of links and collect their hooks
- [`n8n/ai-visibility-google-sheets.json`](n8n/ai-visibility-google-sheets.json): record every week how often AI assistants name your brand and competitors

Import with Workflows → Import from file. Credential: Query Auth, name `token`, value = your Apify token.

The examples and templates send a `source` label, such as `github`, so we can count which ones are used. It adds to an anonymous daily total: no account or input is recorded with it. You can delete it without changing the results.

## Use the tools from Claude, Cursor or any MCP client

Add this remote MCP server. You sign in with your own Apify account, and runs are billed to it (the free trials above apply).

```
https://mcp.apify.com/?tools=parsewelldata/google-keyword-planner,parsewelldata/google-ads-transparency-scraper,parsewelldata/instagram-reels-transcript,parsewelldata/tiktok-transcript,parsewelldata/ai-search-visibility-tracker
```

Then ask, for example:

- "What are the search volume and CPC of these 20 keywords in Germany?"
- "Which Google ads has allbirds.com been running the longest in the US?"
- "Transcribe these five Reels and compare their opening hooks."
- "How often do ChatGPT, Gemini and Perplexity name Asana when asked for project management tools?"

## No code?

Every tool also runs from the Apify web console, exports to CSV, Excel or JSON, and connects to Make, Zapier and n8n.

---

Built by Parsewell. Independent tools, not affiliated with Instagram, TikTok, Meta or Google.
