# Plain HTTP examples

Every tool can be called with one HTTP request that runs it and returns the results (up to 5 minutes).

```bash
# Transcribe a TikTok
curl -X POST "https://api.apify.com/v2/acts/parsewelldata~tiktok-transcript/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://www.tiktok.com/@bbcnews/video/7655247310649183510"], "includeSrt": false, "source": "github"}'

# Search volume and CPC
curl -X POST "https://api.apify.com/v2/acts/parsewelldata~google-keyword-planner/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"mode": "volume", "keywords": ["running shoes", "trail shoes"], "location": "United States", "source": "github"}'

# A competitor's Google ads
curl -X POST "https://api.apify.com/v2/acts/parsewelldata~google-ads-transparency-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"queries": ["allbirds.com"], "region": "US", "maxAdsPerQuery": 50, "source": "github"}'
```

Use the same URL in Make, Zapier, n8n or Google Apps Script with an HTTP POST step.
